from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly, BasePermission
from .models import Challenge
from .serializers import ChallengeSerializer, ChallengeCreateSerializer

class IsAdminOrReadOnly(BasePermission):
    """自定义权限类，检查用户是否为管理员"""
    def has_permission(self, request, view):
        # 只读请求允许所有认证用户
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        # 写入请求需要管理员权限或超级用户权限
        return request.user.is_authenticated and (request.user.role == 'admin' or request.user.is_superuser)

class ChallengeViewSet(viewsets.ModelViewSet):
    """赛题视图集"""
    queryset = Challenge.objects.all()

    def get_serializer_class(self):
        """根据操作选择不同的序列化器"""
        if self.action == 'create' or self.action == 'update' or self.action == 'partial_update':
            return ChallengeCreateSerializer
        return ChallengeSerializer

    def get_permissions(self):
        """根据不同操作设置不同权限"""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminOrReadOnly()]
        return [IsAuthenticatedOrReadOnly()]

    def create(self, request, *args, **kwargs):
        """创建赛题"""
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_create(self, serializer):
        """创建赛题"""
        serializer.save(creator=self.request.user)

    def list(self, request, *args, **kwargs):
        """获取赛题列表"""
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True, context={'request': request})
        return Response(serializer.data)

    def retrieve(self, request, *args, **kwargs):
        """获取赛题详情"""
        instance = self.get_object()
        serializer = self.get_serializer(instance, context={'request': request})
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """更新赛题"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, context={'request': request}, partial=partial)
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['delete'], url_path='clear')
    def clear(self, request, *args, **kwargs):
        """清空所有赛题"""
        if not (request.user.is_authenticated and (request.user.role == 'admin' or request.user.is_superuser)):
            return Response({'detail': '没有权限执行此操作'}, status=403)
        
        try:
            challenges = Challenge.objects.all()
            count = challenges.count()
            
            if count == 0:
                return Response({'detail': '赛题列表已经是空的'}, status=200)
            
            challenges.delete()
            
            return Response({'detail': f'成功清空 {count} 条赛题记录'}, status=200)
        except Exception as e:
            print(f"清空赛题列表时发生错误: {e}")
            return Response({'detail': f'清空赛题列表时发生错误: {str(e)}'}, status=500)