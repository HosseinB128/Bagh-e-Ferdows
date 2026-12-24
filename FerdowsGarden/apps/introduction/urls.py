from django.urls import path
from apps.introduction import views


app_name = 'introduction'
urlpatterns = [
    path('', views.about_view, name='about'),
    path('history/', views.history_view, name='history'),
    path('grounds/', views.grounds_view, name='grounds'),
    path('cinema/', views.cinema_view, name='cinema'),
]