from django.shortcuts import render, get_object_or_404
from .models import Article

def home_page(request):
    articles = Article.objects.order_by('-published_at') # - for descending
    return render(request, 'personal_blog/home_page.html', context={'articles': articles})

def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'personal_blog/article_details_page.html', context={'article': article})
