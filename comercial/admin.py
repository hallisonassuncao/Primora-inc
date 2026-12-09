from django.contrib import admin
from .models import Cliente,Previsao,Tarefa,Notificacao
admin.site.register([Cliente,Previsao,Tarefa,Notificacao])
