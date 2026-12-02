# UD4.3a: formularios basados en ModelForm.

from django import forms
# UD4.3c
from django.core.exceptions import ValidationError
from django.utils import timezone
# UD4.4c
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Div, Field, Layout

# UD4.3a: modelos asociados a los formularios de core.
from .models import (
    Actividad,
    Categoria,
    Profesor,
    SesionClase,
    Reserva,
    Notificacion,
)

# UD4.3a: formulario para crear y actualizar actividades.
class ActividadForm(forms.ModelForm):
    class Meta:
        model = Actividad
        fields = [
            'categoria',
            'nombre',
            'descripcion',
            'duracion_minutos',
            'precio_base',
        ]

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(ActividadForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e
        self.helper.layout = Layout(
            Div(
                Div(Field('categoria'), css_class='col-6'),
                Div(Field('nombre'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('descripcion'), css_class='col-12'),
                css_class='row',
            ),
            Div(
                Div(Field('duracion_minutos'), css_class='col-6'),
                Div(Field('precio_base'), css_class='col-6'),
                css_class='row',
            ),
        )

    # UD4.3c
    # Regla propuesta para el proyecto: duración máxima de 120 minutos.
    def clean_duracion_minutos(self):
        duracion_minutos = self.cleaned_data['duracion_minutos']

        if duracion_minutos > 120:
            raise ValidationError(
                'La duración de la actividad no puede superar los 120 minutos.'
            )

        return duracion_minutos

# UD4.3a: formulario para crear y actualizar profesores.
class ProfesorForm(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = ['usuario', 'nombre', 'apellidos', 'especialidad']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(ProfesorForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e
        self.helper.layout = Layout(
            Div(
                Div(Field('usuario'), css_class='col-12'),
                css_class='row',
            ),
            Div(
                Div(Field('nombre'), css_class='col-6'),
                Div(Field('apellidos'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('especialidad'), css_class='col-12'),
                css_class='row',
            ),
        )

# UD4.3a: formulario para crear y actualizar sesiones de clase.
class SesionClaseForm(forms.ModelForm):
    class Meta:
        model = SesionClase
        fields = [
            'actividad',
            'profesor',
            'fecha_inicio',
            'fecha_fin',
            'aforo',
            'precio',
            'estado',
        ]

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(SesionClaseForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e
        self.helper.layout = Layout(
            Div(
                Div(Field('actividad'), css_class='col-6'),
                Div(Field('profesor'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('fecha_inicio'), css_class='col-6'),
                Div(Field('fecha_fin'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('aforo'), css_class='col-4'),
                Div(Field('precio'), css_class='col-4'),
                Div(Field('estado'), css_class='col-4'),
                css_class='row',
            ),
        )

    # UD4.3c
    # Regla propuesta para el proyecto: aforo máximo de 20 personas.
    def clean_aforo(self):
        aforo = self.cleaned_data['aforo']

        if aforo > 20:
            raise ValidationError(
                'El aforo de la sesión no puede superar las 20 personas.'
            )

        return aforo

    
# UD4.3a: formulario para crear y actualizar reservas.
class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['cliente', 'sesion', 'fecha_creacion', 'estado']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(ReservaForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e

        self.helper.layout = Layout(
            Div(
                Div(Field('cliente'), css_class='col-6'),
                Div(Field('sesion'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('fecha_creacion'), css_class='col-6'),
                Div(Field('estado'), css_class='col-6'),
                css_class='row',
            ),
        )

    # UD4.3c
    # Regla propuesta: la creación de una reserva no puede ser futura.
    def clean_fecha_creacion(self):
        fecha_creacion = self.cleaned_data['fecha_creacion']

        if fecha_creacion > timezone.now():
            raise ValidationError(
                'La fecha de creación de la reserva no puede estar en el futuro.'
            )

        return fecha_creacion

# UD4.3a: formulario para crear y actualizar notificaciones.
class NotificacionForm(forms.ModelForm):
    class Meta:
        model = Notificacion
        fields = [
            'cliente',
            'reserva',
            'asunto',
            'mensaje',
            'canal',
            'fecha_programada',
            'fecha_envio',
            'estado',
        ]

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(NotificacionForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e
        self.helper.layout = Layout(
            Div(
                Div(Field('cliente'), css_class='col-6'),
                Div(Field('reserva'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('asunto'), css_class='col-12'),
                css_class='row',
            ),
            Div(
                Div(Field('mensaje'), css_class='col-12'),
                css_class='row',
            ),
            Div(
                Div(Field('canal'), css_class='col-6'),
                Div(Field('estado'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('fecha_programada'), css_class='col-6'),
                Div(Field('fecha_envio'), css_class='col-6'),
                css_class='row',
            ),
        )
        
# UD4.3a: formulario para crear y actualizar categorías.
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['categoria_padre', 'nombre', 'descripcion']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(CategoriaForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4e
        
        self.helper.layout = Layout(
            Div(
                Div(Field('categoria_padre'), css_class='col-6'),
                Div(Field('nombre'), css_class='col-6'),
                css_class='row',
            ),
            Div(
                Div(Field('descripcion'), css_class='col-12'),
                css_class='row',
            ),
        )