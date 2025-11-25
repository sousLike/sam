from django.urls import path
from . import views



urlpatterns = [
    path('', views.render_main, name ='index'),
    #  path("test/", views.hello, name="test")
    path('add_player/', views.add_player, name='add_player'),
    path('players/', views.player_list, name='player_list')

    
]