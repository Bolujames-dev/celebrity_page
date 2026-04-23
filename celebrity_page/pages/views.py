from django.shortcuts import render
from .models import Biography

def home(request):
    return render(request, 'pages/home.html')

def about(request):
    bio = Biography.objects.all()
    return render(request, 'pages/about.html', {'bio': bio})
