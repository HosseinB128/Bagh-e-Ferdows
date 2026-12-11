from django.shortcuts import render,redirect
from django.contrib import messages
from .forms import MessageForm
from .models import Contact

# ---------------------------------------------------------------------------
def get_contact_info():
    return Contact.objects.first()

def contact(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'پیام شما با موفقیت ثبت شد.')
            return redirect('contact')
        
    else:
         form = MessageForm()
 
    context = {
        'form': form,
        'information':get_contact_info()
     }
    return render(request, 'about_us/contact.html', context)

    
