
<div align="center">

# 🚀 PRIMORA INC

### Sistema Inteligente de Integração Comercial

**Tecnologia • Automação • Inteligência Comercial • Integração de Sistemas**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![REST API](https://img.shields.io/badge/REST_API-DC3545?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)
![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)

![Status](https://img.shields.io/badge/Status-Protótipo_Acadêmico-blue?style=flat-square)
![Architecture](https://img.shields.io/badge/Arquitetura-REST-orange?style=flat-square)
![Development](https://img.shields.io/badge/Desenvolvimento-6_Sprints-success?style=flat-square)

---

[Sobre](#-sobre-o-projeto) •
[Funcionalidades](#-funcionalidades) •
[Arquitetura](#-arquitetura-do-sistema) •
[Instalação](#-instalação-e-execução) •
[API](#-documentação-da-api) •
[Sprints](#-planejamento-das-sprints)

</div>

---

## 📖 Sobre o projeto

O **Primora INC — Integração Comercial** é um protótipo acadêmico desenvolvido com o objetivo de integrar processos comerciais, automatizar atividades operacionais e auxiliar na tomada de decisões estratégicas por meio de dados.

A aplicação centraliza o gerenciamento de clientes, a geração de previsões comerciais, a classificação de oportunidades e a criação de tarefas, disponibilizando uma arquitetura preparada para futuras integrações com serviços externos.

O projeto foi estruturado em seis sprints, contemplando desenvolvimento backend, frontend, banco de dados, APIs REST, regras de negócio, testes e documentação técnica.

---

## 🎯 Objetivos

- Centralizar informações comerciais.
- Automatizar a criação de tarefas.
- Identificar oportunidades de negócio.
- Classificar clientes por prioridade comercial.
- Disponibilizar uma API REST autenticada.
- Preparar a integração com motores externos de previsão.
- Facilitar a comunicação comercial via WhatsApp.
- Aplicar boas práticas de desenvolvimento de software.

---

## ⚡ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 📊 Dashboard | Painel de acompanhamento comercial |
| 👥 Gestão de clientes | Cadastro e gerenciamento de clientes |
| 🧠 Motor de previsão | Geração de scores e sugestões comerciais |
| 🎯 Classificação | Priorização de oportunidades |
| 📋 Gestão de tarefas | Criação e atualização de atividades |
| 💬 WhatsApp | Adaptador para notificações comerciais |
| 🔐 Autenticação | Controle de acesso ao sistema |
| 🔌 API REST | Comunicação com aplicações externas |
| 📚 Swagger | Documentação interativa da API |
| 🗄️ Banco de dados | Persistência das informações |
| 🧪 Testes | Validação básica das funcionalidades |

---

## 🛠️ Tecnologias utilizadas

<div align="center">

<img src="https://skillicons.dev/icons?i=python,django,sqlite,html,css,js,git,github,vscode" />

</div>

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| Django | Framework backend |
| Django REST Framework | Desenvolvimento de APIs REST |
| SQLite | Banco de dados relacional |
| HTML5 | Estrutura das interfaces |
| CSS3 | Estilização das interfaces |
| JavaScript | Interatividade no frontend |
| Swagger | Documentação da API |
| Git | Controle de versionamento |
| GitHub | Hospedagem do código-fonte |
| WhatsApp API | Integração de notificações |

---

## 🏗️ Arquitetura do sistema

O sistema utiliza uma arquitetura modular, separando as interfaces, as regras de negócio, a persistência de dados e os serviços de integração.

```mermaid
flowchart TD
    A["👤 Usuário"] --> B["📊 Dashboard"]
    B --> C["🔐 API REST - Django"]
    C --> D["⚙️ Serviço de Integração"]
    D --> E["🧠 Motor de Previsão"]
    E --> F["🎯 Score Comercial"]
    F --> G[("🗄️ SQLite")]
    G --> H["📋 Gestão de Tarefas"]
    H --> I["💬 WhatsApp"]

    style A fill:#2563eb,color:#fff
    style B fill:#1d4ed8,color:#fff
    style C fill:#166534,color:#fff
    style D fill:#334155,color:#fff
    style E fill:#7c3aed,color:#fff
    style F fill:#ea580c,color:#fff
    style G fill:#0369a1,color:#fff
    style H fill:#475569,color:#fff
    style I fill:#16a34a,color:#fff
```

### Camadas da aplicação

- **Apresentação:** interface de gerenciamento comercial.
- **API:** endpoints REST autenticados.
- **Negócio:** processamento de regras e classificação.
- **Integração:** comunicação com serviços externos.
- **Persistência:** armazenamento de informações no SQLite.

---

## 🧠 Inteligência comercial

O motor de previsão utiliza informações comerciais para gerar um score entre **0 e 100**, auxiliando na identificação de oportunidades.

### Classificação de prioridades

| Score | Prioridade | Ação sugerida |
|---|---|---|
| 70 a 100 | 🔴 Alta | Priorizar contato comercial |
| 40 a 69 | 🟡 Média | Acompanhar oportunidade |
| 0 a 39 | 🟢 Baixa | Manter monitoramento |

### Fluxo de processamento

```mermaid
flowchart LR
    A[Cliente] --> B[Análise de dados]
    B --> C[Score]
    C --> D{Prioridade}
    D --> E[Alta]
    D --> F[Média]
    D --> G[Baixa]
    E --> H[Gerenciamento de tarefas]
    F --> H
    G --> H
```

> O motor simulado utiliza uma heurística baseada em regras de negócio. Não se trata de um modelo de Machine Learning treinado.

---

## 🚀 Instalação e execução

### Pré-requisitos

Antes de iniciar, certifique-se de possuir:

- Python instalado.
- Git instalado.
- Editor de código, como Visual Studio Code.
- Terminal PowerShell ou equivalente.

### 1. Acesse o diretório do projeto

Abra a pasta do projeto no Visual Studio Code e execute os comandos abaixo no terminal.

### 2. Crie o ambiente virtual

```powershell
py -m venv .venv
```

### 3. Ative o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure o banco de dados

```powershell
python manage.py makemigrations comercial
python manage.py migrate
```

### 6. Crie um usuário administrador

```powershell
python manage.py createsuperuser
```

Informe o nome de usuário, e-mail e senha.

### 7. Execute o servidor

```powershell
python manage.py runserver
```

---

## 🌐 Acesso ao sistema

| Ambiente | Endereço |
|---|---|
| 📊 Dashboard | http://127.0.0.1:8000/ |
| ⚙️ Administração | http://127.0.0.1:8000/admin/ |
| 📚 Swagger | http://127.0.0.1:8000/docs/ |

Após iniciar o servidor:

1. Acesse o painel administrativo.
2. Realize a autenticação.
3. Cadastre clientes utilizando dados fictícios.
4. Retorne ao dashboard.
5. Gere previsões comerciais.
6. Acompanhe as tarefas geradas.

---

## 🔌 Documentação da API

A aplicação disponibiliza endpoints REST para comunicação com serviços externos.

### Endpoints de integração

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/api/clientes/{id}/prever/` | Gerar previsão comercial |
| POST | `/api/tarefas/{id}/notificar/` | Solicitar notificação |

### Contrato provisório do motor externo

Exemplo ilustrativo de dados enviados ao motor:

```json
{
    "cliente_id": 1,
    "valor_potencial": 15000,
    "dias_sem_contato": 30
}
```

Exemplo de resposta esperada:

```json
{
    "score": 85,
    "sugestao": "Realizar contato comercial",
    "categoria": "prospeccao"
}
```

As tarefas são atualizadas de acordo com o cliente e a categoria comercial.

A documentação interativa pode ser consultada pelo Swagger:

**http://127.0.0.1:8000/docs/**

---

## ⚙️ Variáveis de ambiente

As integrações externas podem ser configuradas por meio das seguintes variáveis:

| Variável | Finalidade |
|---|---|
| `MOTOR_URL` | Endereço do motor externo |
| `MOTOR_TOKEN` | Token opcional de autenticação |
| `WHATSAPP_URL` | Endpoint completo de mensagens |
| `WHATSAPP_TOKEN` | Token de acesso ao serviço |
| `WHATSAPP_TEMPLATE` | Template aprovado para mensagens |

> Nunca disponibilize tokens, senhas ou credenciais em repositórios públicos.

---

## 💬 Integração com WhatsApp

A aplicação possui um adaptador destinado ao envio de notificações comerciais.

O fluxo contempla:

- Identificação da tarefa comercial.
- Verificação de consentimento.
- Preparação da mensagem.
- Solicitação de envio ao serviço externo.
- Tratamento da resposta da integração.

Quando o endpoint não está configurado, o sistema opera em modo de simulação, sem enviar mensagens reais.

A aceitação de uma solicitação pelo serviço externo não representa confirmação de entrega ao destinatário.

---

## 📅 Planejamento das sprints

O desenvolvimento foi organizado em seis etapas.

| Sprint | Etapa | Escopo |
|---|---|---|
| 01 | 🏗️ Fundação | Ambiente, arquitetura e CRUD |
| 02 | 🔌 Integração | Persistência e adaptador do motor |
| 03 | 🧠 Regras de negócio | Classificação e gestão de tarefas |
| 04 | 💬 Comunicação | Notificações pelo painel e API |
| 05 | 🧪 Qualidade | Testes básicos e tratamento de falhas |
| 06 | 📚 Documentação | Documentação técnica do sistema |

```mermaid
flowchart LR
    S1[Sprint 01] --> S2[Sprint 02]
    S2 --> S3[Sprint 03]
    S3 --> S4[Sprint 04]
    S4 --> S5[Sprint 05]
    S5 --> S6[Sprint 06]
```

---

## 🧪 Testes automatizados

Para executar os testes disponíveis:

```powershell
python manage.py test
```

Os testes básicos auxiliam na validação das funcionalidades e no tratamento de falhas.

---

## 🔒 Segurança e LGPD

O projeto considera princípios de segurança da informação e proteção de dados.

- Autenticação de usuários.
- Controle de acesso.
- Proteção de credenciais.
- Consentimento para notificações.
- Utilização de dados fictícios.
- Separação entre código e configurações sensíveis.

> A aplicação possui finalidade acadêmica e não deve ser utilizada em produção sem revisão de segurança, homologação e adequação à Lei Geral de Proteção de Dados (LGPD).

---

## 📈 Roadmap

### Escopo do protótipo

- [x] Estruturação do ambiente Django.
- [x] Gerenciamento de clientes.
- [x] Banco de dados SQLite.
- [x] API REST.
- [x] Dashboard comercial.
- [x] Motor simulado de previsão.
- [x] Classificação de oportunidades.
- [x] Gerenciamento de tarefas.
- [x] Adaptador de notificações.
- [x] Documentação técnica.

### Evoluções futuras

- [ ] Validação dos contratos reais de integração.
- [ ] Homologação com a plataforma Primora.
- [ ] Autenticação entre serviços.
- [ ] Agendamento automático de tarefas.
- [ ] Retentativas de notificações.
- [ ] Idempotência de notificações.
- [ ] Validação do ambiente de produção.
- [ ] Transferência de conhecimento.

---

## 🎓 Contexto acadêmico

Este projeto foi desenvolvido com finalidade educacional, aplicando conhecimentos relacionados a:

- Desenvolvimento Full Stack.
- Engenharia de software.
- Arquitetura de sistemas.
- Banco de dados relacionais.
- Integração de APIs.
- Automação de processos.
- Segurança da informação.
- Metodologias ágeis.

A integração proprietária com a plataforma Primora ainda não foi validada.

---

## 👨‍💻 Desenvolvedor

<div align="center">

### Hallison Assunção

**Desenvolvimento Full Stack | Tecnologia da Informação**

<a href="https://github.com/hallisonassuncao">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

</div>

---

<div align="center">

### 🚀 PRIMORA INC

**Conectando tecnologia, dados e inteligência comercial.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1d4ed8,100:06b6d4&height=120&section=footer" width="100%" />

</div>
