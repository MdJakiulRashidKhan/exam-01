from django.shortcuts import render


# Create your views here.

def home(request):
    temperature = 30 
    context = {
        'temperature': temperature
    }
    return render(request, 'django.html', context)