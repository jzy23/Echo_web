from django.db import models
from users.models import User

class Challenge(models.Model):
    """赛题模型"""
    title = models.CharField(max_length=200, verbose_name='赛题标题')
    description = models.TextField(verbose_name='赛题描述')
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_challenges', verbose_name='创建者')
    file = models.FileField(upload_to='challenges/', verbose_name='赛题文件', blank=True, null=True)
    external_link = models.URLField(max_length=500, blank=True, null=True, verbose_name='外部链接')
    type = models.CharField(max_length=20, choices=[('perception', '感知'), ('planning', '规控'), ('comprehensive', '综合')], default='perception', verbose_name='赛题类型')
    difficulty = models.CharField(max_length=20, choices=[('A', 'A卷'), ('B', 'B卷'), ('C', 'C卷')], verbose_name='难度')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    deadline = models.DateTimeField(verbose_name='截止时间')

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = '赛题'
        verbose_name_plural = '赛题'