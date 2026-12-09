from django.db import models
class Cliente(models.Model):
    nome=models.CharField(max_length=150)
    telefone=models.CharField(max_length=20,blank=True)
    consentimento=models.BooleanField(default=False)
    valor_potencial=models.DecimalField(max_digits=12,decimal_places=2)
    dias_sem_contato=models.PositiveIntegerField(default=0)
    def __str__(self): return self.nome
class Previsao(models.Model):
    cliente=models.ForeignKey(Cliente,on_delete=models.CASCADE)
    resposta=models.JSONField()
    criada=models.DateTimeField(auto_now_add=True)
class Tarefa(models.Model):
    cliente=models.ForeignKey(Cliente,on_delete=models.CASCADE)
    categoria=models.CharField(max_length=50)
    descricao=models.CharField(max_length=250)
    prioridade=models.CharField(max_length=10,choices=[('alta','Alta'),('media','Média'),('baixa','Baixa')])
    concluida=models.BooleanField(default=False)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['cliente','categoria'],name='tarefa_cliente_categoria')]
class Notificacao(models.Model):
    tarefa=models.ForeignKey(Tarefa,on_delete=models.CASCADE)
    status=models.CharField(max_length=30)
    criada=models.DateTimeField(auto_now_add=True)
