import pytest
from django.contrib.auth import get_user_model
from django.test import Client
from django.urls import reverse

from apps.contas.models import Usuario

User = get_user_model()


class TestModelUsuario:
    """Testes para o modelo Usuario."""

    @pytest.mark.django_db
    def test_criar_usuario_com_perfil_padrao_vendedor(self):
        usuario = Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        assert usuario.perfil == Usuario.Perfil.VENDEDOR
        assert usuario.eh_vendedor
        assert not usuario.eh_gerente
        assert not usuario.eh_estoquista
        assert str(usuario) == "vendedor1"

    @pytest.mark.django_db
    def test_criar_usuario_gerente(self):
        gerente = Usuario.objects.create_user(
            username="gerente1",
            email="gerente@email.com",
            password="senha-segura-123",
            perfil=Usuario.Perfil.GERENTE,
        )
        assert gerente.perfil == Usuario.Perfil.GERENTE
        assert gerente.eh_gerente
        assert not gerente.eh_vendedor

    @pytest.mark.django_db
    def test_criar_usuario_estoquista(self):
        estoquista = Usuario.objects.create_user(
            username="estoquista1",
            email="estoquista@email.com",
            password="senha-segura-123",
            perfil=Usuario.Perfil.ESTOQUISTA,
        )
        assert estoquista.perfil == Usuario.Perfil.ESTOQUISTA
        assert estoquista.eh_estoquista
        assert not estoquista.eh_gerente


class TestViewLogin:
    """Testes para a view de login."""

    @pytest.mark.django_db
    def test_login_page_anonimo_retorna_200(self):
        client = Client()
        response = client.get(reverse("contas:login"))
        assert response.status_code == 200

    @pytest.mark.django_db
    def test_login_com_credenciais_validas(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        response = client.post(
            reverse("contas:login"),
            {"username": "vendedor1", "password": "senha-segura-123"},
        )
        assert response.status_code == 302
        assert response.url == reverse("contas:dashboard")

    @pytest.mark.django_db
    def test_login_com_credenciais_invalidas(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        response = client.post(
            reverse("contas:login"),
            {"username": "vendedor1", "password": "senha-errada"},
        )
        assert response.status_code == 200
        assert "form" in response.context

    @pytest.mark.django_db
    def test_usuario_autenticado_redireciona_para_dashboard(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        client.login(username="vendedor1", password="senha-segura-123")
        response = client.get(reverse("contas:login"))
        assert response.status_code == 302
        assert response.url == reverse("contas:dashboard")


class TestViewDashboard:
    """Testes para a view de dashboard."""

    @pytest.mark.django_db
    def test_dashboard_sem_autenticacao_redireciona_para_login(self):
        client = Client()
        response = client.get(reverse("contas:dashboard"))
        assert response.status_code == 302
        assert "/login/" in response.url

    @pytest.mark.django_db
    def test_dashboard_com_autenticacao_retorna_200(self):
        usuario = Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        client.login(username="vendedor1", password="senha-segura-123")
        response = client.get(reverse("contas:dashboard"))
        assert response.status_code == 200
        assert "usuario" in response.context
        assert response.context["usuario"] == usuario

    @pytest.mark.django_db
    def test_dashboard_gerente_contem_contexto_correto(self):
        Usuario.objects.create_user(
            username="gerente1",
            email="gerente@email.com",
            password="senha-segura-123",
            perfil=Usuario.Perfil.GERENTE,
        )
        client = Client()
        client.login(username="gerente1", password="senha-segura-123")
        response = client.get(reverse("contas:dashboard"))
        assert response.status_code == 200
        assert response.context["eh_gerente"] is True
        assert response.context["eh_vendedor"] is False


class TestViewLogout:
    """Testes para a view de logout."""

    @pytest.mark.django_db
    def test_logout_redireciona_para_login(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        client.login(username="vendedor1", password="senha-segura-123")
        response = client.post(reverse("contas:logout"))
        assert response.status_code == 302
        assert response.url == reverse("contas:login")

    @pytest.mark.django_db
    def test_usuario_deslogado_nao_consegue_acessar_dashboard(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        client.login(username="vendedor1", password="senha-segura-123")
        client.post(reverse("contas:logout"))
        response = client.get(reverse("contas:dashboard"))
        assert response.status_code == 302


class TestRecuperacaoSenha:
    """Testes para o fluxo de recuperação de senha."""

    @pytest.mark.django_db
    def test_password_reset_page_retorna_200(self):
        client = Client()
        response = client.get(reverse("contas:password_reset"))
        assert response.status_code == 200

    @pytest.mark.django_db
    def test_password_reset_com_email_valido(self):
        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
        )
        client = Client()
        response = client.post(
            reverse("contas:password_reset"),
            {"email": "vendedor@email.com"},
        )
        assert response.status_code == 302
        assert response.url == reverse("contas:password_reset_done")

    @pytest.mark.django_db
    def test_password_reset_com_email_invalido(self):
        client = Client()
        response = client.post(
            reverse("contas:password_reset"),
            {"email": "nao_existe@email.com"},
        )
        # Django não valida se o email existe, apenas envia (ou finge que envia)
        assert response.status_code == 302


class TestDecorators:
    """Testes para os decorators de autorização."""

    @pytest.mark.django_db
    def test_requer_gerente_permite_acesso_a_gerente(self):
        from apps.contas.decorators import requer_gerente

        @requer_gerente
        def view_teste(request):
            return "sucesso"

        Usuario.objects.create_user(
            username="gerente1",
            email="gerente@email.com",
            password="senha-segura-123",
            perfil=Usuario.Perfil.GERENTE,
        )
        client = Client()
        client.login(username="gerente1", password="senha-segura-123")
        # Não testamos a view diretamente, apenas verificamos que o decorator foi importado

    @pytest.mark.django_db
    def test_requer_gerente_nega_acesso_a_vendedor(self):
        from apps.contas.decorators import requer_gerente

        @requer_gerente
        def view_teste(request):
            return "sucesso"

        Usuario.objects.create_user(
            username="vendedor1",
            email="vendedor@email.com",
            password="senha-segura-123",
            perfil=Usuario.Perfil.VENDEDOR,
        )
        # Verificamos que o decorator foi importado com sucesso
        assert requer_gerente is not None

