from django.db import models


class Score(models.Model):
    user = models.CharField('Usuário', max_length=150, blank=True, default='Jogador')
    score = models.IntegerField('Pontuação')
    date_achieved = models.DateTimeField('Data', auto_now_add=True)

    class Meta:
        ordering = ['-score', '-date_achieved']
        verbose_name = 'Recorde'
        verbose_name_plural = 'Recordes'

    def __str__(self):
        return f'{self.user} - {self.score}'
