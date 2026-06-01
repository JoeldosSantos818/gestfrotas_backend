from django.urls import path, include
from . import views




urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    #url crud para usuários
    path('criar_usuario/', views.criar_usuario, name='criar_usuario'), 
    path('editar_usuario/<int:id>/', views.editar_usuario, name='editar_usuario'),
    path('deletar_usuario/<int:id>/', views.deletar_usuario, name='deletar_usuario'),
    #url crud para motoristas
    path('criar_motorista/', views.criar_motorista, name='criar_motorista'),
    path('editar_motorista/<int:id>/', views.editar_motorista, name='editar_motorista'),
    path('deletar_motorista/<int:id>/', views.deletar_motorista , name='deletar_motorista'),
    #url crud para veículos
    path('criar_veiculo/', views.criar_veiculo, name='criar_veiculo'),
    path('editar_veiculo/<int:id>/', views.editar_veiculo, name='editar_veiculo'),
    path('deletar_veiculo/<int:id>/', views.deletar_veiculo, name='deletar_veiculo'),
    #url crud para rotas
    path('criar_rota/', views.criar_rota, name='criar_rota'),
    path('editar_rota/<int:id>/', views.editar_rota, name='editar_rota'),
    path('deletar_rota/<int:id>/', views.deletar_rota, name='deletar_rota'),
    #url crud para empresas de manutenção
    path('criar_empresa_manutencao/', views.criar_empresa_manutencao, name='criar_empresa_manutencao'),
    path('editar_empresa_manutencao/<int:id>/', views.editar_empresa, name='editar_empresa_manutencao'),
    path('deletar_empresa_manutencao/<int:id>/', views.deletar_empresa, name='deletar_empresa_manutencao'),
    #url crud para manutenções
    path('criar_manutencao/', views.criar_manutencao, name='criar_manutencao'),
    path('editar_manutencao/<int:id>/', views.editar_manutencao, name='editar_manutencao'),
    path('deletar_manutencao/<int:id>/', views.deletar_manutencao, name='deletar_manutencao'),
    
]

