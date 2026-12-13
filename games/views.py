from django.shortcuts import render
from .models import ScoringDrive
from django.views.generic import ListView


def home(request):
    context = {
        "title": "Georgia Tech vs Duke",
    }
    return render(request, "games/home.html", context)


class ScoringDriveView(ListView):
    template_name = "games/scoring_drives.html"
    model = ScoringDrive