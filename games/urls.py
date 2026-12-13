from django.urls import path

from . import views

app_name = "games"

urlpatterns = [
    path("", views.home, name="home"),
    path("score/", views.ScoringDriveView.as_view(), name="scoringdrives")
]
