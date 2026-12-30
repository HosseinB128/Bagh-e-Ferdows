from django.shortcuts import render, get_object_or_404
from django.db.models import F
from .models import Article
from django.conf import settings

# ----------------------------------------------------------------------------
def show_education_articles(request):
    context = {}
    articles = Article.objects.filter(is_active=True).order_by('-publication_date')
    context['articles'] = articles
    context['media_url'] = settings.MEDIA_URL
    return render(request, 'education/articles.html',context)

# ----------------------------------------------------------------------------
def show_article_detail(request, article_id):
    context = {}
    article = get_object_or_404(Article, id=article_id, is_active=True)
    Article.objects.filter(id=article_id).update(view_count=F('view_count') + 1)
    article.refresh_from_db(fields=['view_count'])
    context['article'] = article
    context['media_url'] = settings.MEDIA_URL
    return render(request, 'education/article_detail.html',context)

# ---------------------------------------------------------------------------

