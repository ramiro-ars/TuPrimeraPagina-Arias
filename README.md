# TuPrimeraPagina+Arias

## Cómo correr el proyecto
1) Crear y activar entorno virtual (opcional si ya existe)
2) Instalar dependencias:
   - pip install django
3) Levantar servidor:
   - python manage.py runserver

## Funcionalidades / URLs
- Inicio: http://127.0.0.1:8000/
- Crear Autor: http://127.0.0.1:8000/autor/nuevo/
- Crear Categoría: http://127.0.0.1:8000/categoria/nueva/
- Crear Post: http://127.0.0.1:8000/post/nuevo/
- Listar Posts: http://127.0.0.1:8000/posts/
- Buscar Post (por título): http://127.0.0.1:8000/buscar/
- Admin: http://127.0.0.1:8000/admin/

## Orden sugerido de prueba
1) Crear Autor
2) Crear Categoría
3) Crear Post
4) Ver listado de posts
5) Buscar posts por título
