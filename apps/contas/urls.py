"""
URLs da aplicação de contas (autenticação e gerenciamento de usuários).
"""

from django.urls import path

from apps.contas import views

app_name = "contas"

urlpatterns = [
    # Autenticação
    path("login/", views.ViewLogin.as_view(), name="login"),
    path("logout/", views.ViewLogout.as_view(), name="logout"),

    # Recuperação de Senha
    path("recuperar-senha/", views.ViewRecuperacaoSenha.as_view(), name="password_reset"),
    path("recuperar-senha/concluida/", views.ViewRecuperacaoSenhaConcluida.as_view(), name="password_reset_done"),
    path("recuperar-senha/<uidb64>/<token>/", views.ViewConfirmarRecuperacaoSenha.as_view(), name="password_reset_confirm"),
    path("recuperar-senha/completa/", views.ViewRecuperacaoSenhaCompleta.as_view(), name="password_reset_complete"),

    # Dashboard
    path("dashboard/", views.ViewDashboard.as_view(), name="dashboard"),
]
