from django.shortcuts import render
from .models import Kingdom

def index(request):
    kingdoms = Kingdom.objects.all()
    return render(request, 'index.html', {'kingdoms': kingdoms})
