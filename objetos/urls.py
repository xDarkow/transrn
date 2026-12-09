from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('editar/<int:pk>/', views.editar, name='editar'),
    path('excluir/<int:pk>/', views.excluir, name='excluir'),
    path('dados/<int:pk>/', views.dados, name='dados_objeto'),
    path('cadastrar/<int:cliente_pk>/', views.cadastrar, name='cadastrar_objeto'),
]
