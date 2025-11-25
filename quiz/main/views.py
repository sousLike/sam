from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.views.generic import ListView, DetailView
from .forms import PlayerForm

from django import forms
from django.contrib.auth.forms import AuthenticationForm

# class CustomLogin(AuthenticationForm):
#    name = forms.CharField(label="Your name", max_length=100)

# class ContactForm(forms.Form):
#    name = forms.CharField(label="Your name", max_length=100)


def render_main(request): 
   return render(request, 'index.html')

# def contacts(request):
#    form = CustomLogin()
#    return render(request, 'contacts.html', {"form": form})

# Пример API эндпоинтов, реализованных в проекте:
def add_player(request):
    # API для добавления игрока
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('player_list')  # Перенаправление на страницу со списком игроков
    else:
        form = PlayerForm()
    
    return render(request, 'add_player.html', {'form': form})
   

def player_list(request):
    # API для получения списка игроков
    players = Player.objects.all()
    return render(request, 'player_list.html', {'players': players})


# Зарезервированная структура для будущей интеграции Steam API
def get_steam_player_stats(steam_id):
    # TODO: Интеграция с Steam Web API
    # url = f"https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v2/?key=API_KEY&steamids={steam_id}"
    # response = requests.get(url)
    # return response.json()
    pass