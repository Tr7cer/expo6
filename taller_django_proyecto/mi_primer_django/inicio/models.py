from django.db import models

# =============================================================
# EJERCICIO: Define el modelo Persona
# =============================================================
# Crea una clase llamada Persona que herede de models.Model
# con los siguientes campos:
#
#   nombre         -> CharField con max_length=100
#   fecha_creacion -> DateTimeField con auto_now_add=True
#
# Además, implementa el método __str__ que retorne self.nombre
#
# Ejemplo de estructura:
#
# class MiModelo(models.Model):
#     campo = models.CharField(max_length=50)
#
#     def __str__(self):
#         return self.campo
# =============================================================

# ESCRIBE TU CÓDIGO AQUÍ:
class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return self.nombre
