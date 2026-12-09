from django.contrib import admin
from .models import Message, Contact

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'title_message', 'register_date', 'is_seen']
    search_fields = [ 'email', 'full_name', 'title_message']
    ordering = ['-register_date']
    
#-----------------------------------------------------------------------------------------------------------------
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = [ 'phone', 'email', 'address']
    search_fields = [ 'email', 'phone']
    
#-----------------------------------------------------------------------------------------------------------------

