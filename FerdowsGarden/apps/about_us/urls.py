from django.urls import path
from apps.about_us import views

urlpatterns = [
    path('contact/',views.contact , name='contact'),

]