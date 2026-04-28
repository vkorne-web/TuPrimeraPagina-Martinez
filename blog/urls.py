from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # Autor
    path('autores/', views.autor_lista, name='autor_lista'),
    path('autores/crear/', views.autor_crear, name='autor_crear'),
    # Categoria
    path('categorias/', views.categoria_lista, name='categoria_lista'),
    path('categorias/crear/', views.categoria_crear, name='categoria_crear'),
    # Post
    path('posts/', views.post_lista, name='post_lista'),
    path('posts/crear/', views.post_crear, name='post_crear'),
    # Busqueda
    path('buscar/', views.buscar, name='buscar'),
]
