from django.db import models
from django.contrib.auth.models import AbstractUser
import os
from django.conf import settings

class User(AbstractUser):
    """自定义用户模型"""
    ROLE_CHOICES = (
        ('user', '普通用户'),
        ('admin', '管理员'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    avatar = models.CharField(max_length=255, null=True, blank=True, verbose_name='头像URL')
    bio = models.TextField(max_length=500, blank=True)
    team_name = models.CharField(max_length=100, blank=True, verbose_name='参赛队伍名称')
    organization = models.CharField(max_length=200, blank=True, verbose_name='学校/组织/单位名称')
    instructors = models.TextField(blank=True, verbose_name='指导老师列表（逗号分隔）')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """保存用户时自动处理角色和创建用户数据目录"""
        # 如果是超级用户，自动设置为管理员角色
        if self.is_superuser:
            self.role = 'admin'
        
        # 保存用户
        super().save(*args, **kwargs)
        
        # 创建用户数据目录
        self.create_user_data_directory()

    def __str__(self):
        return self.username
    
    def create_user_data_directory(self):
        """为用户创建唯一的数据存储目录"""
        # 用户数据根目录
        user_data_root = os.path.join(settings.BASE_DIR, 'user_data')
        
        # 为每个用户创建基于用户名的唯一目录
        user_dir = os.path.join(user_data_root, self.username)
        
        # 创建目录（如果不存在）
        os.makedirs(user_dir, exist_ok=True)
        
        # 创建子目录
        subdirs = ['uploads', 'results', 'temp']
        for subdir in subdirs:
            os.makedirs(os.path.join(user_dir, subdir), exist_ok=True)
        
        return user_dir
    
    def get_user_data_directory(self):
        """获取用户数据目录"""
        user_data_root = os.path.join(settings.BASE_DIR, 'user_data')
        user_dir = os.path.join(user_data_root, self.username)
        return user_dir