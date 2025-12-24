from django.shortcuts import render
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm

from .models import Post


def inicio(request):
    return render(request, "blog/inicio.html")


def crear_autor(request):
    form = AutorForm()
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Autor guardado."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear autor"})


def crear_categoria(request):
    form = CategoriaForm()
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Categoría guardada."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear categoría"})


def crear_post(request):
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "blog/ok.html", {"mensaje": "Post guardado."})
    return render(request, "blog/form.html", {"form": form, "titulo": "Crear post"})

def lista_posts(request):
    posts = Post.objects.all()
    return render(request, "blog/lista_posts.html", {"posts": posts})

def buscar_post(request):
    form = BuscarPostForm(request.GET)
    resultados = []

    if form.is_valid():
        titulo = form.cleaned_data.get("titulo")
        if titulo:
            resultados = Post.objects.filter(titulo__icontains=titulo)

    return render(request, "blog/buscar_post.html", {"form": form, "resultados": resultados})
