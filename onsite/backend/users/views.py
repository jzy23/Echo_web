from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, BasePermission
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import UserSerializer, UserRegisterSerializer, UserLoginSerializer

class IsAdminOrReadOnly(BasePermission):
    """自定义权限类，检查用户是否为管理员"""
    def has_permission(self, request, view):
        # 只读请求允许所有认证用户
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        # 写入请求需要管理员权限或超级用户权限
        return request.user.is_authenticated and (request.user.role == 'admin' or request.user.is_superuser)

class UserViewSet(viewsets.ModelViewSet):
    """用户视图集"""
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        """根据不同操作设置不同权限"""
        if self.action in ['register', 'login', 'token_refresh']:
            return [AllowAny()]
        elif self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated()]
        elif self.action in ['create', 'list']:
            # 创建和列出用户需要管理员权限
            return [IsAuthenticated(), IsAdminOrReadOnly()]
        return super().get_permissions()

    @action(detail=False, methods=['post'], url_path='register')
    def register(self, request):
        """用户注册"""
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], url_path='login')
    def login(self, request):
        """用户登录"""
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            user = authenticate(username=username, password=password)
            if user:
                refresh = RefreshToken.for_user(user)
                return Response({
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'user': UserSerializer(user).data
                }, status=status.HTTP_200_OK)
            return Response({'detail': '无效的用户名或密码'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], url_path='token-refresh')
    def token_refresh(self, request):
        """刷新Token"""
        refresh_token = request.data.get('refresh')
        if refresh_token:
            try:
                refresh = RefreshToken(refresh_token)
                return Response({
                    'access': str(refresh.access_token)
                }, status=status.HTTP_200_OK)
            except Exception:
                return Response({'detail': '无效的刷新令牌'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response({'detail': '刷新令牌是必需的'}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """获取用户详情"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """更新用户信息"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['delete'], url_path='clear')
    def clear(self, request, *args, **kwargs):
        """清空所有普通用户（保留管理员）"""
        if not (request.user.is_authenticated and (request.user.role == 'admin' or request.user.is_superuser)):
            return Response({'detail': '没有权限执行此操作'}, status=403)
        
        try:
            # 只删除普通用户，保留管理员
            users = User.objects.filter(role='user')
            count = users.count()
            
            if count == 0:
                return Response({'detail': '用户列表已经是空的（或只有管理员账户）'}, status=200)
            
            users.delete()
            
            return Response({'detail': f'成功清空 {count} 个普通用户记录'}, status=200)
        except Exception as e:
            print(f"清空用户列表时发生错误: {e}")
            return Response({'detail': f'清空用户列表时发生错误: {str(e)}'}, status=500)