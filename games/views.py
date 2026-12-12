from django.shortcuts import get_object_or_404, render

from .models import Game


def home(request):
    context = {
        title:"Georgia Tech v.s Duke"
    }
    return render(request, 'games/home.html' , context)