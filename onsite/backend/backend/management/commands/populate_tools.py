from django.core.management.base import BaseCommand
from backend.models import Tool, ToolFeature, ToolDownloadLink, ToolSystemRequirement, AcknowledgmentUnit

class Command(BaseCommand):
    """填充工具数据的管理命令"""
    help = '填充初始工具数据'

    def handle(self, *args, **options):
        # 清除现有数据
        Tool.objects.all().delete()
        AcknowledgmentUnit.objects.all().delete()
        
        # 创建工具数据
        tools_data = [
            {
                'title': '地外车仿真环境',
                'icon': 'Cpu',
                'description': '基于物理引擎的高精度地外车仿真环境，支持多种地形和环境条件模拟。',
                'video_url': 'https://example.com/demo-video1.mp4',
                'poster_url': 'https://images.unsplash.com/photo-1517816743773-6e0fd518b4a6?w=600&h=400&fit=crop',
                'features': [
                    '高精度物理引擎模拟',
                    '多种月表地形支持',
                    '实时环境参数调整',
                    '多传感器数据模拟',
                    '支持ROS接口'
                ],
                'download_links': [
                    {
                        'name': 'Windows版安装包',
                        'size': '1.2GB',
                        'url': 'https://github.com/example/rover-sim/releases/download/v1.0.0/rover-sim-windows-v1.0.0.zip'
                    },
                    {
                        'name': 'Linux版安装包',
                        'size': '1.0GB',
                        'url': 'https://github.com/example/rover-sim/releases/download/v1.0.0/rover-sim-linux-v1.0.0.tar.gz'
                    },
                    {
                        'name': '使用文档',
                        'size': '50MB',
                        'url': 'https://github.com/example/rover-sim/releases/download/v1.0.0/rover-sim-manual-v1.0.0.pdf'
                    }
                ],
                'system_requirements': {
                    '操作系统': 'Windows 10/11, Ubuntu 20.04+',
                    '处理器': 'Intel i7 8th Gen或更高',
                    '内存': '16GB或更高',
                    '显卡': 'NVIDIA GTX 1060或更高，支持CUDA 11.0+',
                    '存储空间': '至少5GB空闲空间'
                }
            },
            {
                'title': '算法测试框架',
                'icon': 'Cpu',
                'description': '用于测试和评估地外车控制算法的自动化测试框架，支持多种评估指标。',
                'video_url': '',
                'poster_url': '',
                'features': [
                    '自动化测试流程',
                    '多种评估指标',
                    '可视化结果分析',
                    '支持多种算法语言',
                    '可扩展的测试用例'
                ],
                'download_links': [
                    {
                        'name': 'Python包',
                        'size': '20MB',
                        'url': 'https://github.com/example/rover-test/releases/download/v1.0.0/rover-test-py3-none-any.whl'
                    },
                    {
                        'name': '示例代码',
                        'size': '10MB',
                        'url': 'https://github.com/example/rover-test/releases/download/v1.0.0/rover-test-examples-v1.0.0.zip'
                    },
                    {
                        'name': 'API文档',
                        'size': '5MB',
                        'url': 'https://github.com/example/rover-test/releases/download/v1.0.0/rover-test-api-docs-v1.0.0.pdf'
                    }
                ],
                'system_requirements': {
                    '操作系统': 'Windows, Linux, macOS',
                    'Python版本': '3.8+',
                    '依赖库': 'numpy, scipy, matplotlib'
                }
            },
            {
                'title': '地外车控制SDK',
                'icon': 'Document',
                'description': '用于开发地外车控制算法的软件开发工具包，提供丰富的API和示例代码。',
                'video_url': 'https://example.com/demo-video2.mp4',
                'poster_url': 'https://images.unsplash.com/photo-1581493752352-42b81692207f?w=600&h=400&fit=crop',
                'features': [
                    '完整的API文档',
                    '多种编程语言支持',
                    '丰富的示例代码',
                    '实时调试工具',
                    '支持算法可视化'
                ],
                'download_links': [
                    {
                        'name': 'C++ SDK',
                        'size': '50MB',
                        'url': 'https://github.com/example/rover-sdk/releases/download/v1.0.0/rover-sdk-cpp-v1.0.0.zip'
                    },
                    {
                        'name': 'Python SDK',
                        'size': '30MB',
                        'url': 'https://github.com/example/rover-sdk/releases/download/v1.0.0/rover-sdk-python-v1.0.0.tar.gz'
                    },
                    {
                        'name': 'SDK文档',
                        'size': '20MB',
                        'url': 'https://github.com/example/rover-sdk/releases/download/v1.0.0/rover-sdk-docs-v1.0.0.pdf'
                    }
                ],
                'system_requirements': {
                    '操作系统': 'Windows, Linux',
                    '编译器': 'GCC 9+, MSVC 2019+',
                    'Python版本': '3.8+'
                }
            }
        ]
        
        # 创建工具
        for tool_data in tools_data:
            # 创建工具实例
            tool = Tool.objects.create(
                title=tool_data['title'],
                icon=tool_data['icon'],
                description=tool_data['description'],
                video_url=tool_data['video_url'],
                poster_url=tool_data['poster_url']
            )
            
            # 创建工具特性
            for feature in tool_data['features']:
                ToolFeature.objects.create(tool=tool, feature=feature)
            
            # 创建工具下载链接
            for link in tool_data['download_links']:
                ToolDownloadLink.objects.create(
                    tool=tool,
                    name=link['name'],
                    size=link['size'],
                    url=link['url']
                )
            
            # 创建工具系统要求
            for key, value in tool_data['system_requirements'].items():
                ToolSystemRequirement.objects.create(
                    tool=tool,
                    key=key,
                    value=value
                )
        
        # 创建鸣谢单位
        acknowledgment_units = [
            {
                'name': '国家自然科学基金委员会',
                'description': '提供项目资助和学术指导'
            },
            {
                'name': '吉林大学',
                'description': '参与平台开发和技术支持'
            },
            {
                'name': '同济大学',
                'description': '参与算法评测标准制定和技术支持'
            },
            {
                'name': '睿语智软科技',
                'description': '提供软件开发和技术支持'
            }
        ]
        
        for unit_data in acknowledgment_units:
            AcknowledgmentUnit.objects.create(
                name=unit_data['name'],
                description=unit_data['description']
            )
        
        self.stdout.write(self.style.SUCCESS('成功填充工具数据！'))
