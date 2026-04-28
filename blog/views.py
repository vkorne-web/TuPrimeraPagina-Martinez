from django.shortcuts import render, redirect
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaForm


def index(request):
    posts = Post.objects.all().order_by('-fecha_publicacion')
    return render(request, 'blog/index.html', {'posts': posts})


# ---- AUTOR ----
def autor_lista(request):
    autores = Autor.objects.all()
    return render(request, 'blog/autor_lista.html', {'autores': autores})


def autor_crear(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('autor_lista')
    else:
        form = AutorForm()
    return render(request, 'blog/autor_form.html', {'form': form, 'titulo': 'Nuevo Autor'})


# ---- CATEGORIA ----
def categoria_lista(request):
    categorias = Categoria.objects.all()
    return render(request, 'blog/categoria_lista.html', {'categorias': categorias})


def categoria_crear(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria_lista')
    else:
        form = CategoriaForm()
    return render(request, 'blog/categoria_form.html', {'form': form, 'titulo': 'Nueva Categoría'})


# ---- POST ----
def post_lista(request):
    posts = Post.objects.all().order_by('-fecha_publicacion')
    return render(request, 'blog/post_lista.html', {'posts': posts})


def post_crear(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_lista')
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form, 'titulo': 'Nuevo Post'})


# ---- BUSQUEDA ----
def buscar(request):
    resultados = []
    termino = ""
    if 'termino' in request.GET:
        form = BusquedaForm(request.GET)
        if form.is_valid():
            termino = form.cleaned_data['termino']
            resultados = Post.objects.filter(titulo__icontains=termino)
    else:
        form = BusquedaForm()
    return render(request, 'blog/buscar.html', {
        'form': form,
        'resultados': resultados,
        'termino': termino,
    })
