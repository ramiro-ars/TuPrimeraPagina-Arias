from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("autor/nuevo/", views.crear_autor, name="crear_autor"),
    path("categoria/nueva/", views.crear_categoria, name="crear_categoria"),
    path("post/nuevo/", views.crear_post, name="crear_post"),

    path("posts/", views.lista_posts, name="lista_posts"),
    path("buscar/", views.buscar_post, name="buscar_post"),
]
