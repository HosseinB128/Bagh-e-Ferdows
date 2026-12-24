from django.urls import path
from django.views.generic import TemplateView
from apps.main import views

app_name = 'main'
urlpatterns = [
    path('', views.index, name='home'),



    path('memories/', TemplateView.as_view(template_name='memories/memory_list.html'), name='memories'),
    path('memories/new/', TemplateView.as_view(template_name='memories/memory_create.html'), name='memory_create'),

    path('gallery/', TemplateView.as_view(template_name='gallery/gallery.html'), name='gallery'),
    path('gallery/<int:pk>/', TemplateView.as_view(template_name='gallery/gallery_detail.html'), name='gallery_detail'),

    path('login/', TemplateView.as_view(template_name='accounts/login.html'), name='login'),
    path('register/', TemplateView.as_view(template_name='accounts/register.html'), name='register'),
    ]