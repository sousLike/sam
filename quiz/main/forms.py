# main/forms.py

from django import forms
from .models import Player, Tournament, TournamentTeam

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name', 'nickname', 'kill_ratio', 'headshot_procent', 'world_position']

