# Proyecto Django – TuPrimeraPagina-Arias

Proyecto web desarrollado con Django como **entrega final del curso Python en Coderhouse**.

El proyecto implementa un blog con sistema de usuarios, autenticación, perfil con avatar y panel de administración.

---

## 🚀 Funcionalidades

### 📝 Blog
- Crear autores
- Crear categorías
- Crear posts
- Listar posts
- Buscar posts por título
- Ver detalle de un post
- Editar y borrar posts (**requiere login**)

### 👤 Usuarios
- Registro de usuarios
- Login y logout
- Perfil de usuario
- Edición de perfil
- Avatar de usuario
- Cambio de contraseña

### ⚙️ Administración
- Panel de administración de Django
- Gestión de usuarios
- Gestión de posts, autores y categorías

---

## 🛠️ Tecnologías usadas
- Python 3
- Django
- SQLite
- HTML / Templates de Django

---

## 📦 Instalación y ejecución

### 1. Clonar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd TuPrimeraPagina-Arias

2. Crear y activar entorno virtual

python -m venv venv
source venv/Scripts/activate   # Windows

3. Instalar dependencias

pip install -r requirements.txt


4. Ejecutar migraciones
python manage.py migrate

5. Crear superusuario
python manage.py createsuperuser

6. Levantar el servidor
python manage.py runserver

🌐 Acceso al proyecto

Sitio principal:
👉 http://127.0.0.1:8000/

Panel de administración:
👉 http://127.0.0.1:8000/admin/