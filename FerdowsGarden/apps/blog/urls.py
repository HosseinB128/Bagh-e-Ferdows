from django.urls import path
from django.views.generic import TemplateView
from apps.blog import views

# ---------------------------------------------------------------------------
app_name = 'blog'

urlpatterns = [

    path('education/',views.show_education_articles, name='articles'),
    path('education/articles/<int:article_id>/', views.show_article_detail, name='article_detail'),
    
]