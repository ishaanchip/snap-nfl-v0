from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Game, GameEvent


class GamePagesTests(TestCase):
    def setUp(self):
        self.game = Game.objects.create(
            home_team="Duke", away_team="Georgia Tech", date=date(2026, 10, 1)
        )
        GameEvent.objects.create(
            game=self.game, quarter=1, game_clock="10:15", team="Duke",
            event_type=GameEvent.EventType.TOUCHDOWN, description="Opening drive TD",
        )

    def test_game_list(self):
        response = self.client.get(reverse("games:game_list"))
        self.assertContains(response, "Georgia Tech at Duke")

    def test_game_detail(self):
        response = self.client.get(reverse("games:game_detail", args=[self.game.pk]))
        self.assertContains(response, "Opening drive TD")
