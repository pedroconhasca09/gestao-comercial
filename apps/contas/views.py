
"""
Views da aplicação de contas (autenticação, perfis e gerenciamento de usuários).
"""

from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from apps.contas.forms import (
    FormularioDefinirSenha,
    FormularioLogin,
    FormularioRecuperacaoSenha,
)
from apps.contas.mixins import LoginRequiredHTMXMixin


class ViewLogin(LoginView):
    """
    View de login customizada.
    Renderiza template em `templates/auth/login.html`.
    """
    template_name = "auth/login.html"
    form_class = FormularioLogin
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("contas:dashboard")


class ViewLogout(LogoutView):
    """
    View de logout que redireciona para a página de login.
    """
    next_page = reverse_lazy("contas:login")


class ViewRecuperacaoSenha(PasswordResetView):
    """
    View de recuperação de senha.
    Renderiza template em `templates/auth/password_reset.html`.
    """
    template_name = "auth/password_reset.html"
    email_template_name = "auth/emails/password_reset_email.html"
    subject_template_name = "auth/emails/password_reset_subject.txt"
    form_class = FormularioRecuperacaoSenha
    success_url = reverse_lazy("contas:password_reset_done")


class ViewRecuperacaoSenhaConcluida(PasswordResetDoneView):
    """
    View exibida após submissão bem-sucedida do formulário de recuperação de senha.
    """
    template_name = "auth/password_reset_done.html"


class ViewConfirmarRecuperacaoSenha(PasswordResetConfirmView):
    """
    View de confirmação do link de recuperação de senha.
    """
    template_name = "auth/password_reset_confirm.html"
    form_class = FormularioDefinirSenha
    success_url = reverse_lazy("contas:password_reset_complete")


class ViewRecuperacaoSenhaCompleta(PasswordResetCompleteView):
    """
    View exibida após conclusão bem-sucedida da redefinição de senha.
    """
    template_name = "auth/password_reset_complete.html"


class ViewDashboard(LoginRequiredHTMXMixin, TemplateView):
    """
    Dashboard principal para usuários autenticados.
    Renderiza template em `templates/dashboard/index.html`.
    """
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["usuario"] = self.request.user
        context["eh_gerente"] = self.request.user.eh_gerente
        context["eh_vendedor"] = self.request.user.eh_vendedor
        context["eh_estoquista"] = self.request.user.eh_estoquista
        return context
