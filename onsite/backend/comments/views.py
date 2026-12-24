from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from .models import Comment
from .serializers import CommentSerializer, CommentCreateSerializer

class CommentViewSet(viewsets.ModelViewSet):
    """留言视图集"""
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    pagination_class = PageNumberPagination
    
    def get_permissions(self):
        """根据请求方法设置权限"""
        if self.action == 'create':
            # 创建留言需要登录
            return [permissions.IsAuthenticated()]
        elif self.action in ['update', 'partial_update', 'destroy', 'approve', 'reject']:
            # 更新、删除、批准、拒绝需要是管理员
            return [permissions.IsAdminUser()]
        else:
            # 其他操作不需要登录，以便普通用户也能访问留言列表
            return []
    
    def get_queryset(self):
        """获取留言列表，只返回已通过审核的留言"""
        queryset = super().get_queryset()
        # 检查用户是否已登录且是管理员
        is_admin = False
        if self.request.user.is_authenticated:
            is_admin = self.request.user.is_staff or getattr(self.request.user, 'role', '') == 'admin'
        if not is_admin:
            # 未登录用户或普通用户只能看到已通过审核的留言
            queryset = queryset.filter(status='approved')
        print('是否是管理员:', is_admin)
        print('返回的留言数量:', queryset.count())
        return queryset
    
    def create(self, request, *args, **kwargs):
        """创建留言"""
        serializer = CommentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # 创建留言，自动关联当前用户
        comment = serializer.save(user=request.user)
        
        # 序列化返回
        response_serializer = CommentSerializer(comment)
        return Response(response_serializer.data, status=201)
    
    @action(detail=True, methods=['post'], url_path='approve')
    def approve(self, request, pk=None):
        """审核通过留言"""
        if not request.user.is_staff:
            return Response({'detail': '没有权限执行此操作'}, status=403)
        
        comment = self.get_object()
        comment.status = 'approved'
        comment.save()
        
        serializer = CommentSerializer(comment)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], url_path='reject')
    def reject(self, request, pk=None):
        """拒绝留言"""
        if not request.user.is_staff:
            return Response({'detail': '没有权限执行此操作'}, status=403)
        
        comment = self.get_object()
        comment.status = 'rejected'
        comment.save()
        
        serializer = CommentSerializer(comment)
        return Response(serializer.data)
    
    @action(detail=False, methods=['delete'], url_path='clear')
    def clear(self, request, *args, **kwargs):
        """清空所有留言"""
        if not request.user.is_staff:
            return Response({'detail': '没有权限执行此操作'}, status=403)
        
        try:
            comments = Comment.objects.all()
            count = comments.count()
            
            if count == 0:
                return Response({'detail': '留言列表已经是空的'}, status=200)
            
            comments.delete()
            
            return Response({'detail': f'成功清空 {count} 条留言记录'}, status=200)
        except Exception as e:
            print(f"清空留言列表时发生错误: {e}")
            return Response({'detail': f'清空留言列表时发生错误: {str(e)}'}, status=500)
