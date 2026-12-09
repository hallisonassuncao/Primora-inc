import requests
from rest_framework import serializers,viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Cliente,Previsao,Tarefa,Notificacao
from .services import prever,notificar

def serializer(model):
    return type(model.__name__+'Serializer',(serializers.ModelSerializer,),{'Meta':type('Meta',(),{'model':model,'fields':'__all__'})})
class Clientes(viewsets.ModelViewSet):
    queryset=Cliente.objects.all(); serializer_class=serializer(Cliente)
    @action(detail=True,methods=['post'])
    def prever(self,request,pk=None):
        try:
            p,t=prever(self.get_object()); return Response({'previsao':p.pk,'tarefa':t.pk})
        except (requests.RequestException,ValueError,KeyError,TypeError): return Response({'erro':'Falha no motor preditivo'},status=502)
class Previsoes(viewsets.ReadOnlyModelViewSet):
    queryset=Previsao.objects.all(); serializer_class=serializer(Previsao)
class Tarefas(viewsets.ModelViewSet):
    queryset=Tarefa.objects.all(); serializer_class=serializer(Tarefa)
    @action(detail=True,methods=['post'])
    def notificar(self,request,pk=None):
        try: return Response(serializer(Notificacao)(notificar(self.get_object())).data)
        except ValueError as e: return Response({'erro':str(e)},status=400)
        except (requests.RequestException,KeyError): return Response({'erro':'Falha na integração WhatsApp'},status=502)
class Notificacoes(viewsets.ReadOnlyModelViewSet):
    queryset=Notificacao.objects.all(); serializer_class=serializer(Notificacao)
@login_required
def painel(request):
    return render(request,'painel.html',{'clientes':Cliente.objects.all(),'tarefas':Tarefa.objects.select_related('cliente').all(),'previsoes':Previsao.objects.count(),'notificacoes':Notificacao.objects.count()})
