from django.shortcuts import render, redirect
from .models import Persona

# =============================================================
# EJERCICIO: Implementa la función inicio(request)
# =============================================================
# Esta función debe:
#
# 1. Si request.method == 'POST':
#    - Obtener el campo 'nombre' del formulario:
#      nombre = request.POST.get('nombre')
#    - Crear un objeto Persona en la base de datos:
#      Persona.objects.create(nombre=nombre)
#    - Redirigir al inicio:
#      return redirect('inicio')
#
# 2. En cualquier caso (GET):
#    - Obtener TODOS los objetos Persona de la BD:
#      personas = Persona.objects.all()
#    - Renderizar el template con las personas:
#      return render(request, 'inicio.html', {'personas': personas})
#
# Pista: La estructura básica es:
#
# def mi_vista(request):
#     if request.method == 'POST':
#         # procesar datos
#         pass
#     datos = MiModelo.objects.all()
#     return render(request, 'mi_template.html', {'datos': datos})
# =============================================================

# ESCRIBE TU CÓDIGO AQUÍ:
def inicio(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        Persona.objects.create(nombre=nombre)
        return redirect('inicio')
 
    personas = Persona.objects.all()
    return render(request, 'inicio.html', {'personas': personas})
