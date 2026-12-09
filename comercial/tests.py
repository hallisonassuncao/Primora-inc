from django.test import TestCase
from unittest.mock import patch
from .models import Cliente,Tarefa
from .services import prever,notificar
class FluxoTest(TestCase):
    @patch.dict('os.environ',{'MOTOR_URL':'','WHATSAPP_URL':''})
    def test_fluxo(self):
        c=Cliente.objects.create(nome='Empresa teste',valor_potencial=1000,dias_sem_contato=20,telefone='5561999999999',consentimento=True)
        p,t=prever(c); self.assertEqual(t.prioridade,'alta'); prever(c); self.assertEqual(Tarefa.objects.count(),1); self.assertEqual(notificar(t).status,'simulada')
    def test_acesso(self):
        self.assertEqual(self.client.get('/api/clientes/').status_code,403)
