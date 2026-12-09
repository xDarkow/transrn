from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    path('<int:pk>/', views.dados, name='dados'),
    path('<int:pk>/editar/', views.editar, name='editar'),
    path('<int:pk>/excluir/', views.excluir, name='excluir'),
]
