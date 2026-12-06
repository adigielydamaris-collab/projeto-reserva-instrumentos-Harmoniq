from django.shortcuts import render
from .models import Instrumentos
from django.contrib.auth.decorators import login_required

@login_required
def instrumentosView(request):
    instrumentos = Instrumentos.objects.all()
    context = {
        "instrumentos":instrumentos
    }
    return render(request, "instrumentos/lista.html",context)
def homeView(request):
    instrumentos = Instrumentos.objects.all()
    context = {
        "instrumentos":instrumentos
    }
    return render(request, "instrumentos/home.html",context)