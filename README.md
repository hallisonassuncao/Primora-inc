# Primora INC — Integração comercial
Protótipo acadêmico baseado no escopo de seis sprints. Python, Django, DRF e SQLite.

## Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py makemigrations comercial
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```
Acesse http://127.0.0.1:8000/ e entre com o superusuário. Cadastre clientes em /admin/. Use dados fictícios. Gere previsões no painel. Swagger: /docs/.

## Arquitetura
Painel → API REST autenticada → serviço de integração → motor externo ou simulado → SQLite → tarefas → WhatsApp. A plataforma Primora poderá consumir a API; não há integração proprietária validada.

## Contratos provisórios
POST /api/clientes/{id}/prever/ envia cliente_id, valor_potencial e dias_sem_contato ao MOTOR_URL, esperando score (0–100), sugestao e categoria. MOTOR_TOKEN é opcional conforme contrato real. O score simulado é uma heurística, não um modelo treinado. Prioridade alta >=70, média >=40. Tarefas são atualizadas por cliente e categoria.
POST /api/tarefas/{id}/notificar/ usa WHATSAPP_URL (endpoint completo de mensagens), WHATSAPP_TOKEN e WHATSAPP_TEMPLATE (template aprovado com um parâmetro de texto). Sem URL, registra simulação, sem enviar mensagens. Resposta aceita não significa entrega confirmada. Exige consentimento.

## Testes
Após instalar dependências: `python manage.py test`.

## Sprints
1. Ambiente, arquitetura e CRUD; 2. persistência e adaptador do motor; 3. regras e tarefas; 4. notificações acionadas pelo painel/API; 5. testes básicos e tratamento de falhas; 6. documentação. Pendências: contratos reais, homologação, autenticação de serviço, agendamento automático, retentativas e idempotência de notificações, validação de produção e transferência de conhecimento. Não usar em produção sem revisão de segurança e LGPD.
