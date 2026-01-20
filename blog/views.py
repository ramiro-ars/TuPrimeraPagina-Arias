from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm
from .models import Post


# ---------- VISTAS FUNCIONALES ----------

def inicio(request):
    return render(request, "blog/inicio.html")


@login_required
def crear_autor(request):
    form = AutorForm()
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Autor guardado."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear autor"})


@login_required
def crear_categoria(request):
    form = CategoriaForm()
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Categoría guardada."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear categoría"})


@login_required
def crear_post(request):
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Post guardado."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear post"})


def buscar_post(request):
    form = BuscarPostForm(request.GET)
    resultados = []

    if form.is_valid():
        titulo = form.cleaned_data.get("titulo")
        if titulo:
            resultados = Post.objects.filter(titulo__icontains=titulo)

    return render(
        request,
        "blog/buscar_post.html",
        {"form": form, "resultados": resultados},
    )


def about(request):
    return render(request, "blog/about.html")


# ---------- CLASS BASED VIEWS (CRUD) ----------

class PostListView(ListView):
    model = Post
    template_name = "blog/lista_posts.html"
    context_object_name = "posts"


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"


class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    fields = [
        "titulo",
        "subtitulo",
        "contenido",
        "autor",
        "categoria",
        "imagen",
        "codigo",
    ]
    template_name = "blog/form.html"
    success_url = reverse_lazy("lista_posts")


class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("lista_posts")
