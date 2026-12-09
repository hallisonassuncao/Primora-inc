from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView,SpectacularSwaggerView
from comercial.views import Clientes,Previsoes,Tarefas,Notificacoes,painel
r=DefaultRouter()
for nome,view in [('clientes',Clientes),('previsoes',Previsoes),('tarefas',Tarefas),('notificacoes',Notificacoes)]: r.register(nome,view)
urlpatterns=[path('',painel),path('admin/',admin.site.urls),path('api/',include(r.urls)),path('api/auth/',include('rest_framework.urls')),path('schema/',SpectacularAPIView.as_view(),name='schema'),path('docs/',SpectacularSwaggerView.as_view(url_name='schema'))]
