from django.contrib import admin

from .models import (
    CanalNotificacion,
    EstadoNotificacion,
    EstadoReserva,
    EstadoSesion,
)


# Cambio del proyecto: administrar los catálogos auxiliares desde Django Admin.
admin.site.register(EstadoSesion)
admin.site.register(EstadoReserva)
admin.site.register(CanalNotificacion)
admin.site.register(EstadoNotificacion)
