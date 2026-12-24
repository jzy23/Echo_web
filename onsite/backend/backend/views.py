from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.http import FileResponse
from django.conf import settings
import os
from challenges.models import Challenge
from submissions.models import Submission
from users.models import User
from .models import Tool, AcknowledgmentUnit, Event, News
from .serializers import ToolSerializer, AcknowledgmentUnitSerializer, EventSerializer, NewsSerializer

class TestCaseViewSet(viewsets.ModelViewSet):
    """测试用例视图集"""
    queryset = []
    serializer_class = None

class PerformanceTestViewSet(viewsets.ModelViewSet):
    """性能测试视图集"""
    queryset = []
    serializer_class = None

class ToolsViewSet(viewsets.ViewSet):
    """工具下载视图集"""
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'], url_path='list')
    def get_tools(self, request):
        """获取工具列表"""
        tools = Tool.objects.all()
        serializer = ToolSerializer(tools, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='acknowledgments')
    def get_acknowledgments(self, request):
        """获取鸣谢单位列表"""
        units = AcknowledgmentUnit.objects.all()
        serializer = AcknowledgmentUnitSerializer(units, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='events')
    def get_events(self, request):
        """获取赛事回顾列表"""
        events = Event.objects.all()
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='news')
    def get_news(self, request):
        """获取新闻发布列表"""
        news = News.objects.all()
        serializer = NewsSerializer(news, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='download/(?P<tool_type>[^/]+)/(?P<filename>[^/]+)')
    def download_tool(self, request, tool_type, filename):
        """下载工具文件"""
        # 构建文件路径
        tool_dir = os.path.join(settings.MEDIA_ROOT, 'tools', tool_type)
        file_path = os.path.join(tool_dir, filename)
        
        # 安全检查：防止路径遍历攻击
        try:
            # 获取真实路径
            real_tool_dir = os.path.realpath(tool_dir)
            real_file_path = os.path.realpath(file_path)
            
            # 检查文件路径是否在允许的目录范围内
            if not real_file_path.startswith(real_tool_dir):
                return Response(
                    {'detail': '访问被拒绝'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
        except Exception as e:
            return Response(
                {'detail': '路径安全检查失败'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return Response(
                {'detail': '文件不存在'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # 检查文件是否为常规文件
        if not os.path.isfile(file_path):
            return Response(
                {'detail': '无效的文件路径'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # 打开文件并返回FileResponse
            response = FileResponse(open(file_path, 'rb'))
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
        except Exception as e:
            return Response(
                {'detail': f'下载失败: {str(e)}'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class StatsViewSet(viewsets.ViewSet):
    """平台统计视图集"""
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'], url_path='platform')
    def get_platform_stats(self, request):
        """获取平台统计数据"""
        # 计算统计数据
        challenge_count = Challenge.objects.count()
        submission_count = Submission.objects.count()
        user_count = User.objects.count()
        
        stats = {
            "challenges": challenge_count,
            "submissions": submission_count,
            "users": user_count
        }
        
        return Response(stats)
