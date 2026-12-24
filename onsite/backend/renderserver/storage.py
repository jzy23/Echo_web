# -*- coding: utf-8 -*-
import os
import shutil
from django.conf import settings


def get_user_jobs_root(username: str) -> str:
    """获取用户的任务根目录"""
    # 用户数据根目录
    user_data_root = os.path.join(settings.BASE_DIR, 'user_data', username)
    # 任务目录
    jobs_root = os.path.join(user_data_root, "jobs")
    os.makedirs(jobs_root, exist_ok=True)
    return jobs_root


def get_job_dir(username: str, job_id: str) -> str:
    """获取任务目录，每个用户的任务存储在其自己的目录中"""
    path = os.path.join(get_user_jobs_root(username), job_id)
    os.makedirs(path, exist_ok=True)
    return path


def get_upload_zip_path(username: str, job_id: str) -> str:
    """获取上传文件路径"""
    return os.path.join(get_job_dir(username, job_id), "upload.zip")


def get_meta_path(username: str, job_id: str) -> str:
    """获取元数据文件路径"""
    return os.path.join(get_job_dir(username, job_id), "meta.json")


def get_status_path(username: str, job_id: str) -> str:
    """获取状态文件路径"""
    return os.path.join(get_job_dir(username, job_id), "status.json")


def get_result_zip_path(username: str, job_id: str) -> str:
    """获取结果文件路径"""
    return os.path.join(get_job_dir(username, job_id), "result.zip")


def get_input_path(username: str, job_id: str) -> str:
    """获取输入文件路径"""
    return os.path.join(get_job_dir(username, job_id), "input.json")


def get_result_path(username: str, job_id: str) -> str:
    """获取结果文件路径"""
    return os.path.join(get_job_dir(username, job_id), "result.json")


def remove_job_dir(username: str, job_id: str) -> None:
    """删除任务目录"""
    path = os.path.join(get_user_jobs_root(username), job_id)
    if os.path.isdir(path):
        shutil.rmtree(path, ignore_errors=True)