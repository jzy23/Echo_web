from django.db import models
from users.models import User

class Comment(models.Model):
    """留言模型"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField(max_length=500, verbose_name='留言内容')
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', '待审核'),
            ('approved', '已通过'),
            ('rejected', '已拒绝')
        ],
        default='pending',
        verbose_name='状态'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '留言'
        verbose_name_plural = '留言列表'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.user.username}: {self.content[:20]}...'
