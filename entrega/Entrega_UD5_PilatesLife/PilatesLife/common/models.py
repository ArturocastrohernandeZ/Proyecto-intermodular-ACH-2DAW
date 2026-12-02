from django.db import models

# Cambio del proyecto: catálogo de estados de las sesiones de clase.
class EstadoSesion(models.Model):
    # Código textual utilizado como clave primaria.
    # https://docs.djangoproject.com/en/5.2/ref/models/fields/#primary-key
    codigo = models.CharField(max_length=20, primary_key=True)
    nombre = models.CharField(max_length=50)

    # Representación textual utilizada para mostrar el nombre de la opción.
    def __str__(self):
        return self.nombre


# Cambio del proyecto: catálogo de estados de las reservas.
class EstadoReserva(models.Model):
    # Código textual utilizado como clave primaria.
    # https://docs.djangoproject.com/en/5.2/ref/models/fields/#primary-key
    codigo = models.CharField(max_length=20, primary_key=True)
    nombre = models.CharField(max_length=50)

    # Representación textual utilizada para mostrar el nombre de la opción.
    def __str__(self):
        return self.nombre


# Cambio del proyecto: catálogo de canales de notificación.
class CanalNotificacion(models.Model):
    # Código textual utilizado como clave primaria.
    # https://docs.djangoproject.com/en/5.2/ref/models/fields/#primary-key
    codigo = models.CharField(max_length=20, primary_key=True)
    nombre = models.CharField(max_length=50)

    # Representación textual utilizada para mostrar el nombre de la opción.
    def __str__(self):
        return self.nombre


# Cambio del proyecto: catálogo de estados de las notificaciones.
class EstadoNotificacion(models.Model):
    # Código textual utilizado como clave primaria.
    # https://docs.djangoproject.com/en/5.2/ref/models/fields/#primary-key
    codigo = models.CharField(max_length=20, primary_key=True)
    nombre = models.CharField(max_length=50)

    # Representación textual utilizada para mostrar el nombre de la opción.
    def __str__(self):
        return self.nombre
