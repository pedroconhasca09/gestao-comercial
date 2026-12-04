"""
Mixins para controle de acesso e autorização em class-based views.
"""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseForbidden
from django.shortcuts import redirect


class LoginRequiredHTMXMixin(LoginRequiredMixin):
    """
    Mixin que exige autenticação e retorna uma resposta apropriada
    para requisições HTMX (fragmento HTML) ou redireciona para login (requisição comum).
    """

    def handle_no_permission(self):
        if self.request.headers.get('HX-Request'):
            return HttpResponseForbidden(
                "<p class='text-red-500'>Acesso negado. Faça login para continuar.</p>"
            )
        return redirect('contas:login')


class GerenteRequiredMixin(LoginRequiredHTMXMixin):
    """Mixin que restringe acesso apenas a usuários com perfil GERENTE."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not request.user.eh_gerente:
            if request.headers.get('HX-Request'):
                return HttpResponseForbidden(
                    "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
                )
            return redirect('contas:login')

        return super().dispatch(request, *args, **kwargs)


class VendedorRequiredMixin(LoginRequiredHTMXMixin):
    """Mixin que restringe acesso apenas a usuários com perfil VENDEDOR."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not request.user.eh_vendedor:
            if request.headers.get('HX-Request'):
                return HttpResponseForbidden(
                    "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
                )
            return redirect('contas:login')

        return super().dispatch(request, *args, **kwargs)


class EstoquistaRequiredMixin(LoginRequiredHTMXMixin):
    """Mixin que restringe acesso apenas a usuários com perfil ESTOQUISTA."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not request.user.eh_estoquista:
            if request.headers.get('HX-Request'):
                return HttpResponseForbidden(
                    "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
                )
            return redirect('contas:login')

        return super().dispatch(request, *args, **kwargs)


class GerenteOuEstoquistaRequiredMixin(LoginRequiredHTMXMixin):
    """Mixin que restringe acesso a usuários com perfil GERENTE ou ESTOQUISTA."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not (request.user.eh_gerente or request.user.eh_estoquista):
            if request.headers.get('HX-Request'):
                return HttpResponseForbidden(
                    "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
                )
            return redirect('contas:login')

        return super().dispatch(request, *args, **kwargs)
