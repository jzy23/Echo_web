# -*- coding: utf-8 -*-
import os
import json
import uuid
from datetime import datetime
from typing import Dict, Any, Optional

from .storage import get_job_dir, get_meta_path, get_status_path, get_input_path, get_result_path


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def new_job_id() -> str:
    # 使用完整的 UUID 确保绝对唯一性
    return "job_" + datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex


def load_json(path: str, default: Dict[str, Any]) -> Dict[str, Any]:
    if not os.path.isfile(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: str, data: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def create_job_record(username: str, name: str = "", extra: Dict[str, Any] = None, submission_id: Optional[int] = None) -> Dict[str, Any]:
    if extra is None:
        extra = {}

    job_id = new_job_id()
    get_job_dir(username, job_id)

    meta = {
        "job_id": job_id,
        "name": name,
        "created_at": now_str(),
        "updated_at": now_str(),
        "status": "created",
        "message": "",
        "submission_id": submission_id,
        "extra": extra,
    }
    save_json(get_meta_path(username, job_id), meta)

    status = {
        "job_id": job_id,
        "status": "created",
        "progress": 0.0,
        "message": "",
        "updated_at": now_str(),
    }
    save_json(get_status_path(username, job_id), status)
    
    # 创建空的input.json文件
    input_data = {
        "job_id": job_id,
        "input": {}
    }
    save_json(get_input_path(username, job_id), input_data)
    
    # 创建空的result.json文件
    result_data = {
        "job_id": job_id,
        "status": "created",
        "message": "",
        "timing": {},
        "summary": {},
        "artifacts": {},
        "error": {}
    }
    save_json(get_result_path(username, job_id), result_data)
    
    return meta


def update_job_meta(username: str, job_id: str, **kwargs) -> Dict[str, Any]:
    path = get_meta_path(username, job_id)
    meta = load_json(path, default={"job_id": job_id})
    meta.update(kwargs)
    meta["updated_at"] = now_str()
    save_json(path, meta)
    return meta


def update_job_status(username: str, job_id: str, status: str, progress: float = None, message: str = "") -> Dict[str, Any]:
    path = get_status_path(username, job_id)
    data = load_json(path, default={"job_id": job_id})
    data["status"] = status
    if progress is not None:
        data["progress"] = progress
    if message != "":
        data["message"] = message
    data["updated_at"] = now_str()
    save_json(path, data)

    update_job_meta(username, job_id, status=status, message=message)
    return data


def get_job_meta(username: str, job_id: str) -> Dict[str, Any]:
    return load_json(get_meta_path(username, job_id), default={"job_id": job_id, "status": "unknown"})


def get_job_status(username: str, job_id: str) -> Dict[str, Any]:
    return load_json(get_status_path(username, job_id), default={"job_id": job_id, "status": "unknown"})


def get_job_input(username: str, job_id: str) -> Dict[str, Any]:
    return load_json(get_input_path(username, job_id), default={"job_id": job_id, "input": {}})


def get_job_result(username: str, job_id: str) -> Dict[str, Any]:
    return load_json(get_result_path(username, job_id), default={"job_id": job_id, "status": "unknown"})


def update_job_input(username: str, job_id: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
    path = get_input_path(username, job_id)
    data = load_json(path, default={"job_id": job_id, "input": {}})
    data.update(input_data)
    data["updated_at"] = now_str()
    save_json(path, data)
    return data


def update_job_result(username: str, job_id: str, result_data: Dict[str, Any]) -> Dict[str, Any]:
    path = get_result_path(username, job_id)
    data = load_json(path, default={"job_id": job_id, "status": "unknown"})
    data.update(result_data)
    data["updated_at"] = now_str()
    save_json(path, data)
    return data