from django.shortcuts import render


def home(request):
    context = {
        "title": "Georgia Tech vs Duke",
    }
    return render(request, "games/home.html", context)
