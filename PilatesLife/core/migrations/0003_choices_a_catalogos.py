from django.db import migrations, models
import django.db.models.deletion


# Cambio del proyecto: convertir los cuatro campos con choices en relaciones.
# Conservar los códigos existentes como claves de las tablas auxiliares.
# https://docs.djangoproject.com/en/5.2/ref/migration-operations/#alterfield
class Migration(migrations.Migration):
    dependencies = [
        ("common", "0002_cargar_catalogos"),
        (
            "core",
            "0002_alter_actividad_options_alter_categoria_options_and_more",
        ),
    ]

    operations = [
        # Retirar temporalmente la restricción de reservas confirmadas.
        migrations.RemoveConstraint(
            model_name="reserva",
            name="core_reserva_confirmada_unica",
        ),
        migrations.AlterField(
            model_name="sesionclase",
            name="estado",
            field=models.ForeignKey(
                default="programada",
                on_delete=django.db.models.deletion.PROTECT,
                to="common.estadosesion",
            ),
        ),
        migrations.AlterField(
            model_name="reserva",
            name="estado",
            field=models.ForeignKey(
                default="confirmada",
                on_delete=django.db.models.deletion.PROTECT,
                to="common.estadoreserva",
            ),
        ),
        migrations.AlterField(
            model_name="notificacion",
            name="canal",
            field=models.ForeignKey(
                default="correo",
                on_delete=django.db.models.deletion.PROTECT,
                to="common.canalnotificacion",
            ),
        ),
        migrations.AlterField(
            model_name="notificacion",
            name="estado",
            field=models.ForeignKey(
                default="pendiente",
                on_delete=django.db.models.deletion.PROTECT,
                to="common.estadonotificacion",
            ),
        ),
        # Restaurar la restricción después de convertir el campo estado.
        migrations.AddConstraint(
            model_name="reserva",
            constraint=models.UniqueConstraint(
                fields=["cliente", "sesion"],
                condition=models.Q(estado="confirmada"),
                name="core_reserva_confirmada_unica",
            ),
        ),
    ]
