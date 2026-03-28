# Taller Django - Proyecto Base

## Estructura del proyecto

```
mi_primer_django/
├── config/
│   ├── settings.py   <- Ya configurado (no modificar)
│   ├── urls.py       <- EJERCICIO: agrega las rutas
│   └── wsgi.py       <- Ya configurado (no modificar)
├── inicio/
│   ├── templates/
│   │   └── inicio.html  <- Completo, no modificar
│   ├── migrations/      <- Se genera automáticamente
│   ├── admin.py         <- EJERCICIO NIVEL 3
│   ├── models.py        <- EJERCICIO: define el modelo
│   └── views.py         <- EJERCICIO: implementa la vista
└── manage.py            <- Ya configurado (no modificar)
```

## Archivos que debes implementar (en orden)

1. `inicio/models.py`  — Define el modelo Persona
2. `inicio/views.py`   — Implementa la función inicio()
3. `config/urls.py`    — Agrega la ruta raíz

## Comandos rápidos

```bash
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
