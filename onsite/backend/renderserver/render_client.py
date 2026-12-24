# -*- coding: utf-8 -*-
import os
import json
import requests
from typing import Optional, Dict, Any, Union


class RenderServerError(Exception):
    pass


class RenderServerClient:
    def __init__(self, base_url: str, timeout: int = 60):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def health(self) -> Dict[str, Any]:
        url = f"{self.base_url}/health"
        resp = requests.get(url, timeout=self.timeout)

        if resp.status_code != 200:
            raise RenderServerError(f"health check failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"health response is not json: {e}, body={resp.text}")

    def capabilities(self) -> Dict[str, Any]:
        url = f"{self.base_url}/capabilities"
        resp = requests.get(url, timeout=self.timeout)

        if resp.status_code != 200:
            raise RenderServerError(f"capabilities failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"capabilities response is not json: {e}, body={resp.text}")

    def render(self, job_id: str, input_json: Union[Dict[str, Any], str], output_dir: Optional[str] = None, timeout_sec: Optional[int] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/render"
        
        # 处理 input_json 参数
        if isinstance(input_json, str) and os.path.isfile(input_json):
            # 如果是文件路径，读取文件内容
            with open(input_json, 'r', encoding='utf-8') as f:
                input_data = json.load(f)
        else:
            # 否则直接使用（假设是字典对象）
            input_data = input_json
        
        payload = {
            "job_id": job_id,
            "input_json": input_data,
        }
        if output_dir is not None:
            payload["output_dir"] = output_dir
        if timeout_sec is not None:
            payload["timeout_sec"] = timeout_sec

        # 打印 payload 以便调试
        print(f"\n=== 发送到 RenderServer 的 payload ===")
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        print("====================================\n")

        resp = requests.post(
            url,
            json=payload,  # 使用 json 参数自动处理序列化
            timeout=self.timeout,
        )

        if resp.status_code != 200:
            raise RenderServerError(f"render failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"render response is not json: {e}, body={resp.text}")

    def get_job(self, job_id: str) -> Dict[str, Any]:
        url = f"{self.base_url}/jobs/{job_id}"
        resp = requests.get(url, timeout=self.timeout)

        if resp.status_code != 200:
            raise RenderServerError(f"get job failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"get job response is not json: {e}, body={resp.text}")

    def cancel_job(self, job_id: str) -> Dict[str, Any]:
        url = f"{self.base_url}/cancel/{job_id}"
        resp = requests.post(url, timeout=self.timeout)

        if resp.status_code != 200:
            raise RenderServerError(f"cancel job failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"cancel job response is not json: {e}, body={resp.text}")

    def upload_file(self, job_id: str, file_path: Union[str, Any], file_name: Optional[str] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/upload?job_id={job_id}"
        data = {"job_id": job_id}

        if isinstance(file_path, str):
            # 如果是文件路径
            if not os.path.isfile(file_path):
                raise RenderServerError(f"file not found: {file_path}")
            with open(file_path, "rb") as f:
                filename = file_name or os.path.basename(file_path)
                files = {
                    "file": (filename, f, "application/zip" if filename.endswith(".zip") else "application/octet-stream")
                }
                resp = requests.post(url, data=data, files=files, timeout=self.timeout)
        else:
            # 如果是文件对象
            filename = file_name or "upload.zip"
            files = {
                "file": (filename, file_path, "application/zip" if filename.endswith(".zip") else "application/octet-stream")
            }
            resp = requests.post(url, data=data, files=files, timeout=self.timeout)

        if resp.status_code != 200:
            raise RenderServerError(f"upload failed, code={resp.status_code}, body={resp.text}")

        try:
            return resp.json()
        except Exception as e:
            raise RenderServerError(f"upload response is not json: {e}, body={resp.text}")

    def download_file(self, job_id: str, save_path: str, relative_path: Optional[str] = None) -> str:
        url = f"{self.base_url}/download"
        params = {"job_id": job_id}
        if relative_path is not None:
            params["relative_path"] = relative_path
        with requests.get(url, params=params, stream=True, timeout=self.timeout) as resp:
            if resp.status_code != 200:
                raise RenderServerError(f"download failed, code={resp.status_code}, body={resp.text}")

            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            with open(save_path, "wb") as f:
                for chunk in resp.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        f.write(chunk)

        return save_path