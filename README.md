# 💅 Miyuki Beauty Nails — Aplicación Django

Aplicación web desarrollada con Django para promocionar los servicios de un spa de uñas. Permite visualizar, buscar y gestionar servicios como manicure, pedicure, pestañas, cejas y adicionales.

## 🚀 Requisitos

- Python 3.x
- Django 6.x
- Pillow

## 📦 Instalación

### 1. Clonar o descargar el proyecto

### 2. Crear y activar el entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install django pillow
```

### 4. Aplicar migraciones
```bash
python manage.py migrate
```

### 5. Crear superusuario
```bash
python manage.py createsuperuser
```

### 6. Correr el servidor
```bash
python manage.py runserver
```

## 🌐 Páginas disponibles

| URL | Descripción |
|-----|-------------|
| / | Página de inicio con buscador y carrusel |
| /manicure/ | Servicios de manicure |
| /pedicure/ | Servicios de pedicure |
| /pestanas/ | Servicios de pestañas |
| /cejas/ | Servicios de cejas |
| /adicional/ | Servicios adicionales |
| /formulario/ | Formulario de contacto |
| /admin/ | Panel de administración |

## 🗂 Modelos

Cada servicio tiene los siguientes campos:
- **Nombre** — nombre del servicio
- **Descripción** — descripción detallada
- **Precio** — precio del servicio
- **Imagen** — foto del servicio (guardada en `media/`)
- **Disponible** — indica si el servicio está disponible

## 🖼 Almacenamiento de imágenes

Las imágenes se guardan en la carpeta `media/` del servidor, configurada en `settings.py`:
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## ⚙️ Base de datos

Se utiliza **SQLite** por defecto. La base de datos se crea automáticamente al correr las migraciones.