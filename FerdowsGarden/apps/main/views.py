from django.shortcuts import render

def index(request):
    context= {
        'name':'Ali',
        'age' : 'ahmadi'
    }
    return render(request,'maintemplate.html',context)

    

