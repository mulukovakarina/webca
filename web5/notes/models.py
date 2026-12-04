from django.db import models

# Create your models here.

class Note(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    content = models.TextField('Содержание', blank=True)

    created_at = models.DateTimeField('Дата создания', auto_now_add=True)