from django.urls import path
from . import views

urlpatterns = [
    path("anime/", views.vista, name="secundario"),
    path("index/", views.lala, name="principal"),

    path("formulario/", views.formulario, name="formulario"),

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("usuarios/", views.usuarios_view, name="usuarios"),
    path("usuarios/eliminar/<int:user_id>/", views.eliminar_usuario, name="eliminar_usuario"),
    path("usuarios/actualizar/<int:user_id>/", views.actualizar_usuario, name="actualizar_usuario"),
]
