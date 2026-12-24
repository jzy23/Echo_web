from django.db import models

class Tool(models.Model):
    """工具模型"""
    title = models.CharField(max_length=100, verbose_name='工具名称')
    icon = models.CharField(max_length=50, verbose_name='图标')
    description = models.TextField(verbose_name='工具描述')
    video_url = models.URLField(blank=True, verbose_name='演示视频')
    poster_url = models.URLField(blank=True, verbose_name='视频封面')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '工具'
        verbose_name_plural = '工具管理'
    
    def __str__(self):
        return self.title

class ToolFeature(models.Model):
    """工具特性模型"""
    tool = models.ForeignKey(Tool, related_name='features', on_delete=models.CASCADE, verbose_name='工具')
    feature = models.CharField(max_length=200, verbose_name='特性')
    
    class Meta:
        verbose_name = '工具特性'
        verbose_name_plural = '工具特性管理'
    
    def __str__(self):
        return f'{self.tool.title} - {self.feature}'

class ToolDownloadLink(models.Model):
    """工具下载链接模型"""
    tool = models.ForeignKey(Tool, related_name='download_links', on_delete=models.CASCADE, verbose_name='工具')
    name = models.CharField(max_length=100, verbose_name='下载名称')
    size = models.CharField(max_length=50, verbose_name='文件大小')
    url = models.CharField(max_length=500, verbose_name='下载链接')
    
    class Meta:
        verbose_name = '工具下载链接'
        verbose_name_plural = '工具下载链接管理'
    
    def __str__(self):
        return f'{self.tool.title} - {self.name}'

class ToolSystemRequirement(models.Model):
    """工具系统要求模型"""
    tool = models.ForeignKey(Tool, related_name='system_requirements', on_delete=models.CASCADE, verbose_name='工具')
    key = models.CharField(max_length=100, verbose_name='要求项')
    value = models.CharField(max_length=200, verbose_name='要求值')
    
    class Meta:
        verbose_name = '工具系统要求'
        verbose_name_plural = '工具系统要求管理'
    
    def __str__(self):
        return f'{self.tool.title} - {self.key}'

class AcknowledgmentUnit(models.Model):
    """鸣谢单位模型"""
    name = models.CharField(max_length=100, verbose_name='单位名称')
    description = models.TextField(verbose_name='单位描述')
    
    class Meta:
        verbose_name = '鸣谢单位'
        verbose_name_plural = '鸣谢单位管理'
    
    def __str__(self):
        return self.name

class Event(models.Model):
    """赛事回顾模型"""
    title = models.CharField(max_length=200, verbose_name='赛事标题')
    description = models.TextField(verbose_name='赛事描述')
    image = models.URLField(verbose_name='赛事图片')
    video = models.URLField(blank=True, verbose_name='赛事视频')
    date = models.DateField(verbose_name='赛事日期')
    page_url = models.URLField(blank=True, verbose_name='页面链接')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '赛事回顾'
        verbose_name_plural = '赛事回顾管理'
        ordering = ['-date']
    
    def __str__(self):
        return self.title

class News(models.Model):
    """新闻发布模型"""
    title = models.CharField(max_length=200, verbose_name='新闻标题')
    content = models.TextField(verbose_name='新闻内容')
    image = models.URLField(blank=True, verbose_name='新闻图片')
    video = models.URLField(blank=True, verbose_name='新闻视频')
    date = models.DateField(verbose_name='发布日期')
    page_url = models.URLField(blank=True, verbose_name='页面链接')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '新闻发布'
        verbose_name_plural = '新闻发布管理'
        ordering = ['-date']
    
    def __str__(self):
        return self.title
