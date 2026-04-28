# Entrega 3 - Mi Blog en Django

## 📋 Descripción
Proyecto Web Django con patrón MVT que incluye:
- **Herencia de HTML** (plantilla base `base.html`)
- **3 clases en models**: Autor, Categoria, Post
- **Formularios para insertar datos** en cada modelo
- **Formulario de búsqueda** en la BD (por título de Post)

## 🚀 Cómo ejecutar el proyecto

1. **Asegúrate de tener Python y Django instalados:**
   bash
   python -m django --version

2. **Ve a la carpeta del proyecto y corre las migraciones:**
   bash
   cd "C:\Users\Eb0\Documents\GitHub\Entrega3"
   python manage.py makemigrations
   python manage.py migrate

3. **Inicia el servidor:**
   bash
   python manage.py runserver

4. **Abre el navegador en:** [http://localhost:8000](http://localhost:8000)

## 📂 Funcionalidades y URLs

### Página principal
| Ruta | Descripción |
|------|-------------|
| `/` | Inicio - muestra todos los posts ordenados por fecha |

### Autores
| Ruta | Descripción |
|------|-------------|
| `/autores/` | Lista todos los autores |
| `/autores/crear/` | Formulario para crear un nuevo autor |

### Categorías
| Ruta | Descripción |
|------|-------------|
| `/categorias/` | Lista todas las categorías |
| `/categorias/crear/` | Formulario para crear una nueva categoría |

### Posts
| Ruta | Descripción |
|------|-------------|
| `/posts/` | Lista todos los posts |
| `/posts/crear/` | Formulario para crear un nuevo post |

### Búsqueda
| Ruta | Descripción |
|------|-------------|
| `/buscar/` | Formulario para buscar posts por título |

### Admin
| Ruta | Descripción |
|------|-------------|
| `/admin/` | Panel de administración de Django |

## 📝 Orden sugerido para probar

1. `http://localhost:8000/autores/crear/` - Crear algunos autores
2. `http://localhost:8000/categorias/crear/` - Crear algunas categorías
3. `http://localhost:8000/posts/crear/` - Crear posts asignando autor y categoría
4. `http://localhost:8000/` - Ver los posts en la página principal
5. `http://localhost:8000/buscar/` - Buscar posts por título

## 🧱 Modelos

- **Autor**: nombre, email, bio
- **Categoria**: nombre, descripción
- **Post**: título, contenido, fecha_publicación, autor (FK), categoría (FK)
