from django.db import models


class Game(models.Model):
    """A single game, e.g. Duke vs Georgia Tech."""

    home_team = models.CharField(max_length=100)
    away_team = models.CharField(max_length=100)
    date = models.DateField()
    venue = models.CharField(max_length=200, blank=True)
    home_score = models.PositiveIntegerField(default=0)
    away_score = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.away_team} at {self.home_team} ({self.date})"


class GameEvent(models.Model):
    """Something that happened during a game (a touchdown, turnover, etc.)."""

    class EventType(models.TextChoices):
        TOUCHDOWN = "TD", "Touchdown"
        FIELD_GOAL = "FG", "Field goal"
        TURNOVER = "TO", "Turnover"
        PENALTY = "PEN", "Penalty"
        BIG_PLAY = "BIG", "Big play"
        OTHER = "OTH", "Other"

    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="events")
    quarter = models.PositiveSmallIntegerField()
    game_clock = models.CharField(max_length=5, help_text="Time left in the quarter, e.g. 12:34")
    team = models.CharField(max_length=100)
    event_type = models.CharField(max_length=3, choices=EventType.choices, default=EventType.OTHER)
    description = models.TextField()

    class Meta:
        ordering = ["quarter", "-game_clock"]

    def __str__(self):
        return f"Q{self.quarter} {self.game_clock} - {self.get_event_type_display()}"
