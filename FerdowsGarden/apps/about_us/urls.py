from django.urls import path
from apps.about_us import views
app_name = 'about_us'

urlpatterns = [
    path('contact/',views.contact , name='contact'),

]