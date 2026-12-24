from django.contrib import admin
from .models import Comment

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """留言管理界面"""
    list_display = ['id', 'user', 'content', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['content', 'user__username']
    actions = ['approve_comments', 'reject_comments']
    
    def approve_comments(self, request, queryset):
        """批量通过审核"""
        queryset.update(status='approved')
    approve_comments.short_description = '批量通过审核'
    
    def reject_comments(self, request, queryset):
        """批量拒绝审核"""
        queryset.update(status='rejected')
    reject_comments.short_description = '批量拒绝审核'

