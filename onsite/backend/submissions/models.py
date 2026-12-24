from django.db import models
from users.models import User
from challenges.models import Challenge

class Submission(models.Model):
    """算法提交模型"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions', verbose_name='提交者')
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='submissions', verbose_name='关联赛题')
    file = models.FileField(upload_to='submissions/', verbose_name='提交文件')
    score = models.FloatField(null=True, blank=True, verbose_name='得分')
    stage = models.CharField(max_length=1, choices=[('A', 'A阶段'), ('B', 'B阶段'), ('C', 'C阶段')], default='A', verbose_name='阶段')
    status = models.CharField(max_length=20, choices=[('staged', '暂存'), ('pending', '待评测'), ('reviewing', '待审核'), ('running', '评测中'), ('completed', '已完成'), ('failed', '失败')], default='reviewing', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='提交时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    execution_time = models.FloatField(null=True, blank=True, verbose_name='执行时间(秒)')
    memory_usage = models.FloatField(null=True, blank=True, verbose_name='内存使用(MB)')
    error_message = models.TextField(null=True, blank=True, verbose_name='错误信息')
    result_file = models.FileField(upload_to='results/', null=True, blank=True, verbose_name='结果数据文件')
    video_file = models.FileField(upload_to='videos/', null=True, blank=True, verbose_name='视频回放文件')
    kpi_html_file = models.FileField(upload_to='kpi_reports/', null=True, blank=True, verbose_name='KPI评估报告')
    evaluation_progress = models.FloatField(null=True, blank=True, verbose_name='评测进度(%)')
    evaluation_message = models.TextField(null=True, blank=True, verbose_name='评测消息')
    evaluation_stage = models.CharField(max_length=50, null=True, blank=True, verbose_name='评测阶段')
    job_id = models.CharField(max_length=100, null=True, blank=True, unique=True, verbose_name='RenderServer作业ID')

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = '算法提交'
        verbose_name_plural = '算法提交'

class Evaluation(models.Model):
    """评价模型"""
    submission = models.OneToOneField(Submission, on_delete=models.CASCADE, related_name='evaluation', verbose_name='关联提交')
    accuracy = models.FloatField(null=True, blank=True, verbose_name='准确率')
    efficiency = models.FloatField(null=True, blank=True, verbose_name='效率')
    robustness = models.FloatField(null=True, blank=True, verbose_name='鲁棒性')
    comment = models.TextField(null=True, blank=True, verbose_name='评价 comment')
    evaluator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='evaluations', verbose_name='评价者')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='评价时间')

    def __str__(self):
        return f"Evaluation for {self.submission}"

    class Meta:
        verbose_name = '评价'
        verbose_name_plural = '评价'