"""
搜索建议 API
为搜索框提供 Ajax autocomplete 数据
"""
import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views import View

from blog.models import Article


class SearchSuggestView(View):
    """返回文章标题匹配建议"""

    def get(self, request):
        q = request.GET.get('q', '').strip()
        if not q:
            return JsonResponse({'suggestions': []})

        if len(q) > 50:
            return HttpResponseBadRequest('Query too long')

        # 搜索已发布的文章中标题包含关键字的
        articles = Article.objects.filter(
            status='p',
            title__icontains=q,
        ).order_by('-views')[:8]

        suggestions = [
            {
                'title': article.title,
                'url': article.get_absolute_url(),
            }
            for article in articles
        ]
        return JsonResponse({'suggestions': suggestions})
