from django.urls import path
from . import views

urlpatterns = [
    path("", views.usuarios_lista, name="usuarios"),
    path("usuario/<int:id>/", views.usuario_detalle, name="usuario_detalle"),
]