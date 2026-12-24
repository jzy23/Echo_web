from rest_framework import serializers
from .models import Tool, ToolFeature, ToolDownloadLink, ToolSystemRequirement, AcknowledgmentUnit, Event, News

class ToolFeatureSerializer(serializers.ModelSerializer):
    """工具特性序列化器"""
    class Meta:
        model = ToolFeature
        fields = ['feature']

class ToolDownloadLinkSerializer(serializers.ModelSerializer):
    """工具下载链接序列化器"""
    class Meta:
        model = ToolDownloadLink
        fields = ['name', 'size', 'url']

class ToolSystemRequirementSerializer(serializers.ModelSerializer):
    """工具系统要求序列化器"""
    class Meta:
        model = ToolSystemRequirement
        fields = ['key', 'value']

class ToolSerializer(serializers.ModelSerializer):
    """工具序列化器"""
    features = ToolFeatureSerializer(many=True, read_only=True)
    download_links = ToolDownloadLinkSerializer(many=True, read_only=True)
    
    # 系统要求需要特殊处理，转换为字典格式
    system_requirements = serializers.SerializerMethodField()
    
    class Meta:
        model = Tool
        fields = ['id', 'title', 'icon', 'description', 'video_url', 'poster_url', 'features', 'download_links', 'system_requirements']
    
    def get_system_requirements(self, obj):
        """将系统要求转换为字典格式"""
        requirements = obj.system_requirements.all()
        return {req.key: req.value for req in requirements}

class AcknowledgmentUnitSerializer(serializers.ModelSerializer):
    """鸣谢单位序列化器"""
    class Meta:
        model = AcknowledgmentUnit
        fields = ['id', 'name', 'description']

class EventSerializer(serializers.ModelSerializer):
    """赛事回顾序列化器"""
    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'image', 'video', 'date', 'page_url']

class NewsSerializer(serializers.ModelSerializer):
    """新闻发布序列化器"""
    class Meta:
        model = News
        fields = ['id', 'title', 'content', 'image', 'video', 'date', 'page_url']
