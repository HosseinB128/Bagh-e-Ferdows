from django.shortcuts import render
from .models import Place,TicketPrice

# --------------------------------------------------------------------------------
def about_view(request):
    context = {}
    place = Place.objects.first()
    tickets = TicketPrice.objects.all()
    context['place'] = place
    context['tickets'] = tickets
    return render(request, 'introduction/about.html', context)

# --------------------------------------------------------------------------------
def history_view(request):
    return render(request, 'introduction/history.html')

# --------------------------------------------------------------------------------
def grounds_view(request):
    return render(request, 'introduction/grounds.html')

# --------------------------------------------------------------------------------
def cinema_view(request):
    return render(request, 'introduction/cinema.html')

