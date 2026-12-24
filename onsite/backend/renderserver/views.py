import os
import json
import zipfile
import tempfile
from typing import Optional

from django.conf import settings
from django.http import JsonResponse, FileResponse, HttpResponseNotAllowed, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from .render_client import RenderServerClient, RenderServerError
from .storage import (
    get_upload_zip_path,
    get_result_zip_path,
)
from .job_store import (
    create_job_record,
    update_job_meta,
    update_job_status,
    get_job_meta,
    get_job_status,
    get_job_input,
    get_job_result,
    update_job_input,
    update_job_result,
)


def get_render_client() -> RenderServerClient:
    base_url = getattr(settings, "RENDER_SERVER_BASE_URL", "http://127.0.0.1:9000")
    timeout = int(getattr(settings, "RENDER_SERVER_TIMEOUT", 300))
    return RenderServerClient(base_url=base_url, timeout=timeout)


def json_body(request):
    try:
        body = request.body.decode("utf-8")
        if not body:
            return {}
        return json.loads(body)
    except Exception:
        return {}


@csrf_exempt
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def health_check(request):
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])
    
    client = get_render_client()
    try:
        rs = client.health()
        return JsonResponse({"ok": True, "render_server": rs})
    except RenderServerError as e:
        return JsonResponse({"ok": False, "error": str(e)}, status=500)


@csrf_exempt
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_capabilities(request):
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])
    
    client = get_render_client()
    try:
        rs = client.capabilities()
        return JsonResponse({"ok": True, "render_server": rs})
    except RenderServerError as e:
        return JsonResponse({"ok": False, "error": str(e)}, status=500)


@csrf_exempt
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_job(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    body = json_body(request)
    name = body.get("name", "")
    priority = body.get("priority", 0)
    engine_type = body.get("engine_type", "")
    scenario_name = body.get("scenario_name", "")
    extra = body.get("extra", {})
    submission_id = body.get("submission_id")

    # 使用实际的用户名
    username = request.user.username

    job_extra = {
        "priority": priority,
        "engine_type": engine_type,
        "scenario_name": scenario_name,
        "extra": extra
    }

    meta = create_job_record(username=username, name=name, extra=job_extra, submission_id=submission_id)
    
    response_data = {
        "ok": True,
        "job_id": meta["job_id"],
        "status": meta["status"],
        "message": "job created",
        "meta": {
            "job_id": meta["job_id"],
            "name": meta["name"],
            "submission_id": meta.get("submission_id"),
            "priority": meta["extra"].get("priority", 0),
            "engine_type": meta["extra"].get("engine_type", ""),
            "scenario_name": meta["extra"].get("scenario_name", ""),
            "status": meta["status"],
            "created_at": meta["created_at"],
            "updated_at": meta["updated_at"],
            "extra": meta["extra"].get("extra", {})
        }
    }
    
    return JsonResponse(response_data)


@csrf_exempt
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_job(request, job_id: str):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    file_obj = request.FILES.get("file")
    if not file_obj:
        return JsonResponse({"ok": False, "error": "missing file field: file"}, status=400)

    # 验证文件类型是否为 zip
    if not file_obj.name.endswith('.zip'):
        return JsonResponse({"ok": False, "error": "only zip files are allowed"}, status=400)

    # 使用实际的用户名
    username = request.user.username

    # 获取作业元数据，验证用户权限
    job_meta = get_job_meta(username, job_id)
    if not job_meta or job_meta.get("status") == "unknown":
        return JsonResponse({"ok": False, "error": "job not found or access denied"}, status=404)

    local_zip = get_upload_zip_path(username, job_id)
    os.makedirs(os.path.dirname(local_zip), exist_ok=True)

    # 保存上传的 zip 文件
    with open(local_zip, "wb+") as dst:
        for chunk in file_obj.chunks():
            dst.write(chunk)

    # 更新作业元数据
    update_job_meta(
        username, 
        job_id, 
        upload_filename=file_obj.name, 
        local_upload_path=local_zip,
        file_size=file_obj.size,
        content_type=file_obj.content_type
    )
    update_job_status(username, job_id, "uploaded", progress=5.0, message="file uploaded to django")

    client = get_render_client()
    try:
        # 上传到 RenderServer
        rs = client.upload_file(job_id=job_id, file_path=local_zip)
        update_job_meta(username, job_id, render_upload_response=rs)
        
        if rs.get("ok") and rs.get("status") == "uploaded":
            update_job_status(username, job_id, "uploaded", progress=10.0, message=rs.get("message", "upload received"))
        else:
            update_job_status(username, job_id, "queued", progress=10.0, message="file forwarded to render server")
        
        response_data = {
            "ok": True,
            "job_id": job_id,
            "status": rs.get("status", "queued"),
            "message": rs.get("message", "file forwarded to render server"),
            "storage": rs.get("storage", {}),
            "render_server": rs,
            "file_info": {
                "filename": file_obj.name,
                "size": file_obj.size,
                "content_type": file_obj.content_type
            }
        }
        
        return JsonResponse(response_data)
    except RenderServerError as e:
        error_message = str(e)
        update_job_status(username, job_id, "failed", message=error_message)
        
        error_response = {
            "ok": False,
            "job_id": job_id,
            "status": "failed",
            "progress": 0.0,
            "message": error_message,
            "stage": "",
            "updated_at": "",
            "error": {
                "code": "RENDER_SERVER_ERROR",
                "message": error_message,
                "detail": "Error communicating with RenderServer"
            },
            "artifacts": {}
        }
        
        return JsonResponse(error_response, status=500)


@csrf_exempt
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def start_job(request, job_id: str):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    body = json_body(request)
    
    username = request.user.username
    
    meta = get_job_meta(username, job_id)
    
    # 从请求体获取参数
    input_json = body.get("input_json")
    output_dir = body.get("output_dir")
    timeout_sec = body.get("timeout_sec")
    
    # 获取试题信息
    question_type = body.get("question_type", "")
    question_title = body.get("question_title", "")
    question_id = body.get("question_id", "")
    submission_id = body.get("submission_id", "")
    
    # 生成临时 JSON 文件，确保包含完整的试题信息
    import tempfile
    import os
    import json
    
    if input_json and os.path.isfile(input_json):
        # 如果提供了 input_json 文件，读取并添加试题信息
        try:
            with open(input_json, 'r', encoding='utf-8') as f:
                input_data = json.load(f)
        except Exception as e:
            # 如果读取失败，使用默认配置
            input_data = {
                "run_mode": body.get("run_mode", "batch"),
                "input": {
                    "entry_hint": body.get("entry_hint", ""),
                    "auto_detect_root": body.get("auto_detect_root", True),
                    "auto_generate_input": body.get("auto_generate_input", True),
                    "engine": {
                        "type": meta.get("extra", {}).get("engine_type", "vehicle_dynamics"),
                        "solver": body.get("solver", "default"),
                        "version": body.get("version", "1.0"),
                        "exe": body.get("engine_exe", getattr(settings, "RENDER_ENGINE_EXE", r"Windows\PakDemo.exe")),
                        "working_dir": body.get("engine_working_dir", getattr(settings, "RENDER_ENGINE_WORKING_DIR", r"Windows"))
                    },
                    "scenario": {
                        "name": meta.get("extra", {}).get("scenario_name", "DLC_60kph"),
                        "category": body.get("category", "handling"),
                        "duration": body.get("duration", 10.0),
                        "time_step": body.get("time_step", 0.001)
                    },
                    "resources": {
                        "cpu_cores": body.get("cpu_cores", 8),
                        "memory_mb": body.get("memory_mb", 8192),
                        "gpu_index": body.get("gpu_index", 0)
                    },
                    "output": {
                        "write_report": body.get("write_report", True),
                        "write_images": body.get("write_images", True),
                        "write_video": body.get("write_video", False),
                        "write_curves": body.get("write_curves", True),
                        "package_result": body.get("package_result", True)
                    },
                    "extra": meta.get("extra", {}).get("extra", {})
                }
            }
    else:
        # 如果没有提供 input_json，使用默认配置
        input_data = {
            "run_mode": body.get("run_mode", "batch"),
            "input": {
                "entry_hint": body.get("entry_hint", ""),
                "auto_detect_root": body.get("auto_detect_root", True),
                "auto_generate_input": body.get("auto_generate_input", True),
                "engine": {
                    "type": meta.get("extra", {}).get("engine_type", "vehicle_dynamics"),
                    "solver": body.get("solver", "default"),
                    "version": body.get("version", "1.0"),
                    "exe": body.get("engine_exe", getattr(settings, "RENDER_ENGINE_EXE", r"Windows\PakDemo.exe")),
                    "working_dir": body.get("engine_working_dir", getattr(settings, "RENDER_ENGINE_WORKING_DIR", r"Windows"))
                },
                "scenario": {
                    "name": meta.get("extra", {}).get("scenario_name", "DLC_60kph"),
                    "category": body.get("category", "handling"),
                    "duration": body.get("duration", 10.0),
                    "time_step": body.get("time_step", 0.001)
                },
                "resources": {
                    "cpu_cores": body.get("cpu_cores", 8),
                    "memory_mb": body.get("memory_mb", 8192),
                    "gpu_index": body.get("gpu_index", 0)
                },
                "output": {
                    "write_report": body.get("write_report", True),
                    "write_images": body.get("write_images", True),
                    "write_video": body.get("write_video", False),
                    "write_curves": body.get("write_curves", True),
                    "package_result": body.get("package_result", True)
                },
                "extra": meta.get("extra", {}).get("extra", {})
            }
        }
    
    # 确保添加 job_id 和试题信息
    input_data["job_id"] = job_id
    input_data["question"] = {
        "type": question_type,
        "title": question_title,
        "id": question_id,
        "submission_id": submission_id
    }
    
    # 直接使用 input_data，不需要临时文件
    client = get_render_client()
    try:
        rs = client.render(
            job_id=job_id, 
            input_json=input_data,
            output_dir=output_dir,
            timeout_sec=timeout_sec
        )
        
        # 保存渲染请求信息
        render_info = {
            "job_id": job_id,
            "input_json": input_data,  # 直接保存 input_data 字典
            "output_dir": output_dir,
            "timeout_sec": timeout_sec
        }
        
        update_job_meta(username, job_id, render_start_response=rs, render_info=render_info)
        update_job_input(username, job_id, render_info)
        update_job_status(username, job_id, "queued", progress=15.0, message="job submitted to render server")
        
        response_data = {
            "ok": True,
            "job_id": job_id,
            "status": "queued",
            "message": "job submitted to render server",
            "render_server": rs
        }
        
        return JsonResponse(response_data)
    except RenderServerError as e:
        error_message = str(e)
        update_job_status(username, job_id, "failed", message=error_message)
        
        error_response = {
            "ok": False,
            "job_id": job_id,
            "status": "failed",
            "progress": 0.0,
            "message": error_message,
            "stage": "",
            "updated_at": "",
            "error": {
                "code": "RENDER_SERVER_ERROR",
                "message": error_message,
                "detail": "Error communicating with RenderServer"
            },
            "artifacts": {}
        }
        
        return JsonResponse(error_response, status=500)
    # 不再需要 finally 块，因为我们不再使用临时文件


def sync_status_from_render_server(username: str, job_id: str):
    client = get_render_client()
    rs = client.get_job(job_id)

    rs_status = rs.get("status", "unknown")
    rs_progress = float(rs.get("progress", 0.0))
    rs_message = rs.get("message", "")
    rs_stage = rs.get("stage", "")
    rs_updated_at = rs.get("updated_at", "")
    rs_runtime = rs.get("runtime", {})
    rs_simulation = rs.get("simulation", {})
    rs_artifacts = rs.get("artifacts", {})
    rs_error = rs.get("error", {})
    rs_result = rs.get("result", {})

    update_job_meta(
        username, 
        job_id, 
        render_status_response=rs,
        stage=rs_stage,
        updated_at=rs_updated_at,
        runtime=rs_runtime,
        simulation=rs_simulation,
        artifacts=rs_artifacts,
        error=rs_error,
        result=rs_result
    )
    update_job_status(username, job_id, rs_status, progress=rs_progress, message=rs_message)
    return rs


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_status(request, job_id: str):
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])

    username = request.user.username

    try:
        rs = sync_status_from_render_server(username, job_id)
    except Exception:
        rs = None

    job_meta = get_job_meta(username, job_id)
    job_status = get_job_status(username, job_id)
    
    # 构建响应数据
    response_data = {
        "ok": True,
        "job_id": job_id,
        "status": job_status.get("status", "unknown"),
        "progress": job_status.get("progress", 0.0),
        "message": job_status.get("message", ""),
        "stage": job_meta.get("stage", ""),
        "updated_at": job_meta.get("updated_at", ""),
        "runtime": job_meta.get("runtime", {}),
        "simulation": job_meta.get("simulation", {}),
        "artifacts": job_meta.get("artifacts", {}),
        "result": job_meta.get("result", {}),
        "error": job_meta.get("error", {}),
        "meta": {
            "job_id": job_meta.get("job_id", ""),
            "name": job_meta.get("name", ""),
            "submission_id": job_meta.get("submission_id"),
            "priority": job_meta.get("extra", {}).get("priority", 0),
            "engine_type": job_meta.get("extra", {}).get("engine_type", ""),
            "scenario_name": job_meta.get("extra", {}).get("scenario_name", ""),
            "status": job_meta.get("status", "unknown"),
            "created_at": job_meta.get("created_at", ""),
            "updated_at": job_meta.get("updated_at", ""),
            "extra": job_meta.get("extra", {}).get("extra", {})
        },
        "render_server": rs
    }

    # 添加文件信息
    if job_meta.get("upload_filename"):
        response_data["file_info"] = {
            "filename": job_meta.get("upload_filename"),
            "size": job_meta.get("file_size"),
            "content_type": job_meta.get("content_type"),
            "local_path": job_meta.get("local_upload_path")
        }

    return JsonResponse(response_data)


@csrf_exempt
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_job(request, job_id: str):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    username = request.user.username

    client = get_render_client()
    try:
        rs = client.cancel_job(job_id)
        update_job_meta(username, job_id, render_cancel_response=rs)
        update_job_status(username, job_id, "cancelled", message="job cancelled")
        
        response_data = {
            "ok": True,
            "job_id": job_id,
            "status": "cancelled",
            "message": "job cancelled",
            "render_server": rs
        }
        
        return JsonResponse(response_data)
    except RenderServerError as e:
        error_response = {
            "ok": False,
            "job_id": job_id,
            "status": "failed",
            "message": str(e)
        }
        
        return JsonResponse(error_response, status=500)


def pull_result_from_render_server(username: str, job_id: str, relative_path: Optional[str] = None) -> str:
    client = get_render_client()
    save_path = get_result_zip_path(username, job_id)
    client.download_file(job_id, save_path, relative_path)
    update_job_meta(username, job_id, local_result_path=save_path)
    return save_path


@csrf_exempt
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def download_result(request, job_id: str):
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])

    # 使用实际的用户名
    username = request.user.username
    file_type = request.GET.get("file_type")
    file_name = request.GET.get("file_name")

    # 处理特定文件类型
    if file_type == "kpi_html":
        file_name = "kpi_html.html"
    elif file_type == "result_json":
        file_name = "result.json"
    elif not file_name:
        file_name = f"{job_id}_result.zip"

    # 从 RenderServer 下载文件
    client = get_render_client()
    try:
        import requests
        # 构建下载 URL
        url = f"{client.base_url}/download"
        params = {"job_id": job_id}
        if file_name != f"{job_id}_result.zip":
            params["relative_path"] = file_name
        
        # 发送请求到 RenderServer
        render_response = requests.get(url, params=params, stream=True, timeout=client.timeout)
        
        if render_response.status_code != 200:
            return JsonResponse({"ok": False, "job_id": job_id, "error": "File not found on RenderServer"}, status=404)
        
        # 获取文件的 MIME 类型
        content_type = render_response.headers.get('Content-Type', 'application/octet-stream')
        
        # 对于 kpi_html.html，直接在浏览器中打开
        if file_type == "kpi_html":
            response = HttpResponse(render_response.content, content_type="text/html")
            response['Content-Disposition'] = f'inline; filename="{file_name}"'
        else:
            # 其他文件触发下载
            response = HttpResponse(render_response.content, content_type=content_type)
            response['Content-Disposition'] = f'attachment; filename="{file_name}"'
        
        return response
        
    except requests.exceptions.RequestException as e:
        return JsonResponse({"ok": False, "job_id": job_id, "error": f"Error communicating with RenderServer: {str(e)}"}, status=500)
    except Exception as e:
        return JsonResponse({"ok": False, "job_id": job_id, "error": str(e)}, status=500)
