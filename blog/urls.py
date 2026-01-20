from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("autor/nuevo/", views.crear_autor, name="crear_autor"),
    path("categoria/nueva/", views.crear_categoria, name="crear_categoria"),
    path("post/nuevo/", views.crear_post, name="crear_post"),

    # Listado y búsqueda (lo vamos a adaptar)
    path("posts/", views.PostListView.as_view(), name="lista_posts"),
    path("posts/<int:pk>/", views.PostDetailView.as_view(), name="post_detalle"),
    path("posts/<int:pk>/editar/", views.PostUpdateView.as_view(), name="post_editar"),
    path("posts/<int:pk>/borrar/", views.PostDeleteView.as_view(), name="post_borrar"),

    path("buscar/", views.buscar_post, name="buscar_post"),
    path("about/", views.about, name="about"),
]




