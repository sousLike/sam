from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.


class Player(models.Model):
    name = models.CharField(max_length=124, blank=False, null=False, verbose_name="Имя")
    nickname = models.CharField(max_length=255, blank=False, null=False, verbose_name="Никнейм")
    kill_ratio = models.DecimalField(verbose_name="К/Д", null=True, decimal_places=2, max_digits=5)
    headshot_procent = models.PositiveIntegerField(verbose_name="Процент попадания в голову", null=True)
    world_position = models.PositiveIntegerField(verbose_name="Место в рейтинге", null=True)

    def __str__(self):
        return self.nickname
    

class TournamentFormat(models.Model):
    format = models.CharField(verbose_name="Формат турнира", null=False, blank=False, max_length=124)

    def __str__(self):
        return self.format


class Sponsor(models.Model):
    name = models.CharField(max_length=124, verbose_name="название спонсора")


    def __str__(self):
        return self.name

class Trainer(models.Model):
    name = models.CharField(verbose_name="Имя тренера", max_length=124, blank=False, null=False)
    player = models.OneToOneField(Player, verbose_name="игрок", null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.name


class TournamentTeam(models.Model):
    name = models.CharField(verbose_name="Название команды", max_length=124, blank=False, null=False)
    sponsor = models.ForeignKey(Sponsor, verbose_name="Спонсоры команды", blank=True, null=True, on_delete=models.SET_NULL)
    team_pos = models.PositiveIntegerField(verbose_name="Позиция команды", default=1)
    players = models.ManyToManyField(Player, verbose_name="Игроки")
    treiner = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Тренер команды")


    def clean(self) -> None:
        super().clean()
        if self.players.count > 8:
            raise ValidationError("Максимум 8 игроков")

    def __str__(self):
        return self.name

# class Match(models.Model):
#     team_one = models.OneToOneField(TournamentTeam, unique=True, verbose_name="Команда 1", on_delete=models.SET_NULL, null=True)
#     team_two = models.OneToOneField(TournamentTeam, unique=True, verbose_name="Команда 2", on_delete=models.SET_NULL, null=True)
#     match_winner = models.ForeignKey(TournamentTeam, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Победитель матча")

#     def __str__(self):
#         return self.match_winner.name
    
# class UpperNet(models.Model)

class Tournament(models.Model):
    name = models.CharField(verbose_name="Название турнира", max_length=124, blank=False, null=False, unique=True)
    date = models.DateTimeField(verbose_name="Дата проведения", auto_now_add=True)
    teams = models.ManyToManyField(TournamentTeam, verbose_name="Команды", related_name="tournaments_participated")
    prize_pool = models.DecimalField(verbose_name="Выигрыш", decimal_places=2,max_digits=20, blank=False, null=False)
    format = models.OneToOneField(TournamentFormat, on_delete=models.CASCADE, verbose_name="Формат турнира")
    tournament_sponsor = models.ManyToManyField(Sponsor, verbose_name="Спонсоры турнира")
    mvp = models.OneToOneField(Player, on_delete=models.SET_NULL, default=None, blank=True, null=True)    
    tournament_winner = models.ForeignKey(TournamentTeam, verbose_name="Победитель турнира", default=None, null=True, blank=True, on_delete=models.SET_NULL, related_name="tournaments_won")

    def clean(self) -> None:
        super().clean()
        if self.teams.count > 16:
            raise ValidationError("Максимум 16 команд") 

    def __str__(self):
        return self.name

