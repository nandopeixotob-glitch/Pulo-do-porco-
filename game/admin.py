from django.contrib import admin
from .models import Score


@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = ('user', 'score', 'date_achieved')
    search_fields = ('user',)
    ordering = ('-score', '-date_achieved')
