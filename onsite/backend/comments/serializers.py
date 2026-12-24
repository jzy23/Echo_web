from rest_framework import serializers
from .models import Comment
from users.serializers import UserSerializer

class CommentSerializer(serializers.ModelSerializer):
    """留言序列化器"""
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'user', 'content', 'status', 'created_at']
        read_only_fields = ['id', 'user', 'status', 'created_at']

class CommentCreateSerializer(serializers.ModelSerializer):
    """创建留言序列化器"""
    class Meta:
        model = Comment
        fields = ['content']
