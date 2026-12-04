"""
Formulários para autenticação e gerenciamento de usuários.
"""

from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordResetForm,
    SetPasswordForm,
)

from apps.contas.models import Usuario


class FormularioLogin(AuthenticationForm):
    """Formulário customizado de login com estilos Tailwind."""

    username = forms.CharField(
        max_length=255,
        widget=forms.TextInput(
            attrs={
                "class": "w-full px-4 py-3 border border-white/20 rounded-2xl "
                         "bg-white/10 backdrop-blur-md text-white placeholder-white/50 "
                         "focus:outline-none focus:ring-2 focus:ring-white/40 focus:border-transparent",
                "placeholder": "Nome de usuário",
                "autocomplete": "username",
            }
        ),
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "w-full px-4 py-3 border border-white/20 rounded-2xl "
                         "bg-white/10 backdrop-blur-md text-white placeholder-white/50 "
                         "focus:outline-none focus:ring-2 focus:ring-white/40 focus:border-transparent",
                "placeholder": "Senha",
                "autocomplete": "current-password",
            }
        ),
    )

    class Meta:
        model = Usuario
        fields = ("username", "password")


class FormularioRecuperacaoSenha(PasswordResetForm):
    """Formulário de recuperação de senha com estilos Tailwind."""

    email = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(
            attrs={
                "class": "w-full px-4 py-3 border border-white/20 rounded-2xl "
                         "bg-white/10 backdrop-blur-md text-white placeholder-white/50 "
                         "focus:outline-none focus:ring-2 focus:ring-white/40 focus:border-transparent",
                "placeholder": "Seu e-mail",
                "autocomplete": "email",
            }
        ),
    )


class FormularioDefinirSenha(SetPasswordForm):
    """Formulário para definir/redefinir senha com estilos Tailwind."""

    new_password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "w-full px-4 py-3 border border-white/20 rounded-2xl "
                         "bg-white/10 backdrop-blur-md text-white placeholder-white/50 "
                         "focus:outline-none focus:ring-2 focus:ring-white/40 focus:border-transparent",
                "placeholder": "Nova senha",
                "autocomplete": "new-password",
            }
        ),
        label="Nova senha",
    )

    new_password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "w-full px-4 py-3 border border-white/20 rounded-2xl "
                         "bg-white/10 backdrop-blur-md text-white placeholder-white/50 "
                         "focus:outline-none focus:ring-2 focus:ring-white/40 focus:border-transparent",
                "placeholder": "Confirme a nova senha",
                "autocomplete": "new-password",
            }
        ),
        label="Confirmação da senha",
    )
