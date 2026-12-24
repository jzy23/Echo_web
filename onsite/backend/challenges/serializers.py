from rest_framework import serializers
from .models import Challenge
from users.models import User

class ChallengeSerializer(serializers.ModelSerializer):
    """赛题序列化器"""
    creator = serializers.StringRelatedField()
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Challenge
        fields = ['id', 'title', 'description', 'creator', 'file', 'file_url', 'external_link', 'type', 'difficulty', 'is_active', 'created_at', 'updated_at', 'deadline']
        read_only_fields = ['id', 'created_at', 'updated_at', 'creator']

    def get_file_url(self, obj):
        """获取文件URL"""
        if obj.file:
            return self.context['request'].build_absolute_uri(obj.file.url)
        return None

class ChallengeCreateSerializer(serializers.ModelSerializer):
    """创建赛题序列化器"""
    class Meta:
        model = Challenge
        fields = ['title', 'description', 'file', 'external_link', 'type', 'difficulty', 'is_active', 'deadline']

    def create(self, validated_data):
        validated_data['creator'] = self.context['request'].user
        return super().create(validated_data)