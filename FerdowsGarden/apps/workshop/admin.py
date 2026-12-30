from django.contrib import admin
from .models import Workshop, WorkshopStatus, WorkshopGallery

# --------------------------------------------------------------------------------
@admin.register(WorkshopStatus)
class WorkshopStatusAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)

# --------------------------------------------------------------------------------
@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_time_workshop', 'venue', 'teacher', 'status', 'is_active')
    list_filter = ('status', 'is_active')
    search_fields = ('title', 'venue', 'teacher')

# --------------------------------------------------------------------------------
@admin.register(WorkshopGallery)
class WorkshopGalleryAdmin(admin.ModelAdmin):
    list_display = ('workshop', 'image')
    search_fields = ('workshop__title',)
