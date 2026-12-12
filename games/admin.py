from django.contrib import admin

from .models import Game, GameEvent


class GameEventInline(admin.TabularInline):
    model = GameEvent
    extra = 1


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ("away_team", "home_team", "date", "away_score", "home_score")
    inlines = [GameEventInline]


@admin.register(GameEvent)
class GameEventAdmin(admin.ModelAdmin):
    list_display = ("game", "quarter", "game_clock", "team", "event_type")
    list_filter = ("game", "event_type", "quarter")
