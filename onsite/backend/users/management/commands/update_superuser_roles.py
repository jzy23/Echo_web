from django.core.management.base import BaseCommand
from users.models import User

class Command(BaseCommand):
    """
    更新所有超级用户的角色为管理员
    """
    help = '更新所有超级用户的角色为管理员'

    def handle(self, *args, **kwargs):
        # 获取所有超级用户
        superusers = User.objects.filter(is_superuser=True)
        
        # 统计更新的用户数
        updated_count = 0
        
        for user in superusers:
            if user.role != 'admin':
                user.role = 'admin'
                user.save()
                updated_count += 1
                self.stdout.write(self.style.SUCCESS(f'已更新用户 {user.username} 的角色为管理员'))
            else:
                self.stdout.write(self.style.INFO(f'用户 {user.username} 已经是管理员角色'))
        
        self.stdout.write(self.style.SUCCESS(f'\n更新完成，共更新了 {updated_count} 个超级用户的角色'))
