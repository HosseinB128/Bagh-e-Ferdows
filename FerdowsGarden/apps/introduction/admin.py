from django.contrib import admin
from .models import VisitorGroup, Place, TicketPrice

#-----------------------------------------------------------------------------------------------------------------
@admin.register(VisitorGroup)
class VisitorGroupAdmin(admin.ModelAdmin):
    list_display = ['title']
    search_fields = ['title']
    ordering = ['title']

#-----------------------------------------------------------------------------------------------------------------
@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ['title', 'visiting_hour', 'visiting_day', 'register_date']
    search_fields = ['title', 'visiting_hour', 'visiting_day']
    ordering = ['-register_date']

#-----------------------------------------------------------------------------------------------------------------
@admin.register(TicketPrice)
class TicketPriceAdmin(admin.ModelAdmin):
    list_display = ['visitor_group', 'place', 'price']
    search_fields = ['visitor_group__title','place__title']
    ordering = ['price']

