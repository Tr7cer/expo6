from django.contrib import admin
from django.urls import path

# =============================================================
# EJERCICIO: Configura las rutas URL
# =============================================================
# Debes:
# 1. Importar la función 'inicio' desde inicio.views:
#    from inicio.views import inicio
#
# 2. Agregar la ruta raíz en urlpatterns:
#    path('', inicio, name='inicio'),
#
# La lista urlpatterns ya tiene la ruta del admin incluida.
# Solo debes agregar la importación y la nueva ruta.
# =============================================================

urlpatterns = [
    path('admin/', admin.site.urls),
    # AGREGA TU RUTA AQUÍ:
]
