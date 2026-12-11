from django.urls import path
from django.views.generic import TemplateView
from apps.main import views

urlpatterns = [
    path('', views.index, name='home'),

    path('about/', TemplateView.as_view(template_name='introduction/about.html'), name='about'),
    path('about/history/', TemplateView.as_view(template_name='introduction/history.html'), name='history'),
    path('about/grounds/', TemplateView.as_view(template_name='introduction/grounds.html'), name='grounds'),
    path('about/cinema/', TemplateView.as_view(template_name='introduction/cinema.html'), name='cinema'),

    path('education/', TemplateView.as_view(template_name='education/articles.html'), name='education'),
    path('education/articles/<int:pk>/', TemplateView.as_view(template_name='education/article_detail.html'), name='article_detail'),
    path('education/workshops/', TemplateView.as_view(template_name='education/workshops.html'), name='workshops'),
    path('education/workshops/<int:pk>/', TemplateView.as_view(template_name='education/workshop_detail.html'), name='workshop_detail'),

    path('memories/', TemplateView.as_view(template_name='memories/memory_list.html'), name='memories'),
    path('memories/new/', TemplateView.as_view(template_name='memories/memory_create.html'), name='memory_create'),

    path('gallery/', TemplateView.as_view(template_name='gallery/gallery.html'), name='gallery'),
    path('gallery/<int:pk>/', TemplateView.as_view(template_name='gallery/gallery_detail.html'), name='gallery_detail'),

    path('login/', TemplateView.as_view(template_name='accounts/login.html'), name='login'),
    path('register/', TemplateView.as_view(template_name='accounts/register.html'), name='register'),
    path('contact/', TemplateView.as_view(template_name='about_us/contact.html'), name='contact'),
]