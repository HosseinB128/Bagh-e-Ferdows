from django.urls import path
from apps.workshop import views


app_name = 'workshop'
urlpatterns = [
    path('education/workshops/', views.ShowWorkshopView.as_view(), name='workshop_list'),
    path('education/workshops/ongoing/', views.ShowWorkshopOngoingView.as_view(), name='workshop_ongoing'),
    path('education/workshops/held/', views.ShowWorkshopHeldView.as_view(), name='workshop_held'),
    path('education/workshops/<int:pk>/', views.ShowWorkshopDetailView.as_view(), name='workshop_report'),
]