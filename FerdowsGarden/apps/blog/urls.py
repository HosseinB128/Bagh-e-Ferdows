from django.urls import path
from django.views.generic import TemplateView
from apps.blog import views

# ---------------------------------------------------------------------------
app_name = 'blog'

urlpatterns = [

    path('education/',views.show_education_articles, name='articles'),
    path('education/articles/<int:article_id>/', views.show_article_detail, name='article_detail'),
    path('education/workshops/', views.show_workshops, name='workshops'),
    path('education/workshops/<int:pk>/', TemplateView.as_view(template_name='education/workshop_detail.html'), name='workshop_detail'),

]