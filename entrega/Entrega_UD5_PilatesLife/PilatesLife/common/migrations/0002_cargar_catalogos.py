from django.db import migrations


# Cambio del proyecto: códigos y nombres procedentes de los choices anteriores.
CATALOGOS = {
    "EstadoSesion": [
        ("programada", "Programada"),
        ("cancelada", "Cancelada"),
        ("finalizada", "Finalizada"),
    ],
    "EstadoReserva": [
        ("confirmada", "Confirmada"),
        ("cancelada", "Cancelada"),
    ],
    "CanalNotificacion": [
        ("correo", "Correo"),
        ("telegram", "Telegram"),
    ],
    "EstadoNotificacion": [
        ("pendiente", "Pendiente"),
        ("enviada", "Enviada"),
        ("fallida", "Fallida"),
    ],
}


# Cambio del proyecto: introducir las opciones antes de convertir los campos.
# Obtener los modelos históricos mediante apps.get_model.
# https://docs.djangoproject.com/en/5.2/topics/migrations/#data-migrations
def cargar_catalogos(apps, schema_editor):
    alias = schema_editor.connection.alias

    for nombre_modelo, opciones in CATALOGOS.items():
        modelo = apps.get_model("common", nombre_modelo)

        for codigo, nombre in opciones:
            modelo.objects.using(alias).create(codigo=codigo, nombre=nombre)


# Cambio del proyecto: retirar las opciones iniciales al revertir la migración.
# https://docs.djangoproject.com/en/5.2/ref/migration-operations/#runpython
def vaciar_catalogos(apps, schema_editor):
    alias = schema_editor.connection.alias

    for nombre_modelo, opciones in CATALOGOS.items():
        modelo = apps.get_model("common", nombre_modelo)
        codigos = [codigo for codigo, nombre in opciones]
        modelo.objects.using(alias).filter(codigo__in=codigos).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("common", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(cargar_catalogos, vaciar_catalogos),
    ]
