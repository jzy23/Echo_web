from django.core.management.base import BaseCommand
from users.models import User

class Command(BaseCommand):
    help = '创建用户账号'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='用户名')
        parser.add_argument('password', type=str, help='密码')
        parser.add_argument('--email', type=str, default='', help='邮箱')
        parser.add_argument('--role', type=str, default='user', choices=['user', 'admin'], help='用户角色')

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']
        email = options['email']
        role = options['role']

        # 检查用户是否已存在
        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f'用户 {username} 已存在'))
            return

        # 创建新用户
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            role=role
        )

        self.stdout.write(self.style.SUCCESS(f'用户 {username} 创建成功，角色: {role}'))
