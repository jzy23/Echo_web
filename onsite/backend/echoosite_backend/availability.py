from django.http import JsonResponse

class AvailabilityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path_info
        if path.startswith(('/media/', '/onsite/media/', '/sdk/', '/docs/', '/tools/')) or 'download' in path.lower():
            return JsonResponse({'detail': '暂未开放下载'}, status=403)
        # Tools, news and challenge management cannot accept file uploads in this release.
        if request.FILES:
            return JsonResponse({'detail': '评测及文件上传暂未开放'}, status=403)
        return self.get_response(request)
