"""
Decorators para autorização e controle de acesso baseado em perfis de usuário.
"""

from functools import wraps

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect


def requer_gerente(view_func):
    """Decorator que restringe acesso apenas a usuários com perfil GERENTE."""
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.eh_gerente:
            return view_func(request, *args, **kwargs)

        if request.headers.get('HX-Request'):
            return HttpResponseForbidden(
                "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
            )

        return redirect('login')
    return wrapper


def requer_vendedor(view_func):
    """Decorator que restringe acesso apenas a usuários com perfil VENDEDOR."""
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.eh_vendedor:
            return view_func(request, *args, **kwargs)

        if request.headers.get('HX-Request'):
            return HttpResponseForbidden(
                "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
            )

        return redirect('login')
    return wrapper


def requer_estoquista(view_func):
    """Decorator que restringe acesso apenas a usuários com perfil ESTOQUISTA."""
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.eh_estoquista:
            return view_func(request, *args, **kwargs)

        if request.headers.get('HX-Request'):
            return HttpResponseForbidden(
                "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
            )

        return redirect('login')
    return wrapper


def requer_gerente_ou_estoquista(view_func):
    """Decorator que restringe acesso a usuários com perfil GERENTE ou ESTOQUISTA."""
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.eh_gerente or request.user.eh_estoquista:
            return view_func(request, *args, **kwargs)

        if request.headers.get('HX-Request'):
            return HttpResponseForbidden(
                "<p class='text-red-500'>Acesso negado. Perfil insuficiente.</p>"
            )

        return redirect('login')
    return wrapper
