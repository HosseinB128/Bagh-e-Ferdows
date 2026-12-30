from django.db.models import F
from .models import Workshop
from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.shortcuts import render
from django.conf import settings

# --------------------------------------------------------------------------------
class ShowWorkshopView(View):
    def get(self, request):
        return render(request, 'education/workshops.html')

# --------------------------------------------------------------------------------
class ShowWorkshopListView(ListView):
    template_name = 'education/workshop_list.html'
    paginate_by = 3
    status_title = None
    
    def get_queryset(self):
        return Workshop.objects.filter(
            status__title = self.status_title, is_active = True,).order_by('-date_time_workshop')
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_title'] = self.status_title
        context['page_title'] = f'کارگاه‌های {self.status_title}'
        context['is_held'] = self.status_title == 'برگزار شده'
        context['media_url'] = settings.MEDIA_URL
        return context

# --------------------------------------------------------------------------------
class ShowWorkshopOngoingView(ShowWorkshopListView):
    status_title = 'در حال برگزاری'

# --------------------------------------------------------------------------------
class ShowWorkshopHeldView(ShowWorkshopListView):
    status_title = 'برگزار شده'

# --------------------------------------------------------------------------------
class ShowWorkshopDetailView(DetailView):
    model = Workshop
    template_name = 'education/workshop_report.html'
    context_object_name = 'workshop'
    
    def get_queryset(self):
        return Workshop.objects.filter(status__title='برگزار شده', is_active=True)
    
    def get_object(self, queryset=None):
        workshop= super().get_object(queryset)
        Workshop.objects.filter(pk=workshop.pk).update(report_view_count=F('report_view_count') + 1)
        workshop.refresh_from_db(fields=['report_view_count'])
        return workshop
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['media_url'] = settings.MEDIA_URL
        return context
        