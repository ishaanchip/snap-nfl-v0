from django.db import models

# Create your models here.

class ScoringDrive(models.Model):
    result = models.CharField()
    drive_play_yard_details = models.CharField()
    play_summary = models.CharField(max_length=300)
    quarter  =models.CharField()
    quarter_clock = models.CharField()
    scoring_team = models.CharField()


  
