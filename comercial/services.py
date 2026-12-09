import os, requests
from django.db import transaction
from .models import Previsao,Tarefa,Notificacao

def prever(cliente):
    dados={'cliente_id':cliente.pk,'valor_potencial':float(cliente.valor_potencial),'dias_sem_contato':cliente.dias_sem_contato}
    url=os.getenv('MOTOR_URL')
    if url:
        r=requests.post(url,json=dados,headers={'Authorization':'Bearer '+os.getenv('MOTOR_TOKEN','')},timeout=10); r.raise_for_status(); resposta=r.json()
    else:
        resposta={'score':min(100,cliente.dias_sem_contato*4+float(cliente.valor_potencial)/1000),'sugestao':'Retomar contato comercial','categoria':'follow-up','simulado':True}
    score=float(resposta['score']); descricao=resposta['sugestao']; categoria=resposta['categoria']
    if not 0<=score<=100 or not isinstance(descricao,str) or not 0<len(descricao)<=250 or not isinstance(categoria,str) or not 0<len(categoria)<=50: raise ValueError('Resposta inválida do motor')
    with transaction.atomic():
        p=Previsao.objects.create(cliente=cliente,resposta=resposta)
        t,_=Tarefa.objects.update_or_create(cliente=cliente,categoria=categoria,defaults={'descricao':descricao,'prioridade':'alta' if score>=70 else 'media' if score>=40 else 'baixa','concluida':False})
    return p,t

def notificar(tarefa):
    c=tarefa.cliente
    if not c.consentimento or not c.telefone: raise ValueError('Consentimento e telefone obrigatórios')
    url=os.getenv('WHATSAPP_URL')
    if url:
        r=requests.post(url,headers={'Authorization':'Bearer '+os.getenv('WHATSAPP_TOKEN','')},json={'messaging_product':'whatsapp','to':c.telefone,'type':'template','template':{'name':os.environ['WHATSAPP_TEMPLATE'],'language':{'code':'pt_BR'},'components':[{'type':'body','parameters':[{'type':'text','text':tarefa.descricao}]}]}},timeout=10); r.raise_for_status()
    return Notificacao.objects.create(tarefa=tarefa,status='aceita_api' if url else 'simulada')
