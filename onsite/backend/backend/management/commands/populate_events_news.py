from django.core.management.base import BaseCommand
from backend.models import Event, News

class Command(BaseCommand):
    """填充赛事回顾和新闻发布数据的管理命令"""
    help = '填充初始赛事回顾和新闻发布数据'

    def handle(self, *args, **options):
        # 清除现有数据
        Event.objects.all().delete()
        News.objects.all().delete()
        
        # 创建赛事回顾数据
        events_data = [
            {
                'title': '第一届地外车算法挑战赛',
                'description': '首届地外车控制算法挑战赛圆满结束，来自全国各地的选手展示了精彩的算法设计。',
                'image': 'https://images.unsplash.com/photo-1504639725590-34d0984388bd?w=400&h=200&fit=crop',
                'video': 'https://example.com/event1-video.mp4',
                'date': '2025-06-15',
                'page_url': '/events/first-challenge'
            },
            {
                'title': '地外车导航算法研讨会',
                'description': '行业专家共同探讨地外车导航算法的最新进展和未来发展方向。',
                'image': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=400&h=200&fit=crop',
                'video': 'https://example.com/event2-video.mp4',
                'date': '2025-08-20',
                'page_url': '/events/navigation-seminar'
            },
            {
                'title': '第二届地外车算法挑战赛',
                'description': '第二届挑战赛在难度和规模上都有了显著提升，吸引了更多高校和企业参与。',
                'image': 'https://images.unsplash.com/photo-1551650975-87deedd944c3?w=400&h=200&fit=crop',
                'video': 'https://example.com/event3-video.mp4',
                'date': '2025-12-01',
                'page_url': '/events/second-challenge'
            },
            {
                'title': '地外车技术成果展示会',
                'description': '展示了最新的地外车技术成果和算法应用案例，促进了行业交流与合作。',
                'image': 'https://images.unsplash.com/photo-1488590528505-98d2b5aba04b?w=400&h=200&fit=crop',
                'video': 'https://example.com/event4-video.mp4',
                'date': '2026-01-05',
                'page_url': '/events/tech-showcase'
            }
        ]
        
        # 创建赛事回顾
        for event_data in events_data:
            Event.objects.create(**event_data)
        
        # 创建新闻发布数据
        news_data = [
            {
                'title': '平台新增月表环境模拟模块',
                'content': '为了提供更真实的测试环境，平台新增了高精度月表环境模拟模块，支持多种地形和光照条件。',
                'image': 'https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=400&h=200&fit=crop',
                'video': 'https://example.com/news1-video.mp4',
                'date': '2026-01-10',
                'page_url': '/news/moon-simulation'
            },
            {
                'title': '第三届地外车算法挑战赛启动',
                'content': '第三届地外车控制算法挑战赛正式启动，本次比赛将引入更复杂的任务场景和评估指标。',
                'image': 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=400&h=200&fit=crop',
                'video': 'https://example.com/news2-video.mp4',
                'date': '2026-01-05',
                'page_url': '/news/challenge-start'
            },
            {
                'title': '平台用户突破1000人',
                'content': '经过半年的运营，平台注册用户已突破1000人，感谢大家的支持和参与！',
                'image': 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=400&h=200&fit=crop',
                'video': 'https://example.com/news3-video.mp4',
                'date': '2025-12-20',
                'page_url': '/news/user-milestone'
            },
            {
                'title': '算法评估系统升级完成',
                'content': '平台算法评估系统已完成升级，新增了多项性能指标和可视化分析功能。',
                'image': 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=400&h=200&fit=crop',
                'video': 'https://example.com/news4-video.mp4',
                'date': '2025-12-10',
                'page_url': '/news/evaluation-upgrade'
            }
        ]
        
        # 创建新闻发布
        for news_item in news_data:
            News.objects.create(**news_item)
        
        self.stdout.write(self.style.SUCCESS('成功填充赛事回顾和新闻发布数据！'))
