# UD4.3a: formularios basados en ModelForm.

from django import forms

# UD4.3a: modelos asociados a los formularios de billing.
from .models import Cliente, Factura, Cobro
# UD4.3b
from django.core.exceptions import ValidationError
# UD4.4c
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Div, Field, Layout



# UD4.3a: formulario compartido para crear y actualizar clientes.
class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'apellidos', 'nif', 'email']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(ClienteForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4d
        self.helper.layout = Layout(
            Div(
                Div(
                    Field('nombre'),
                    css_class='col-3',
                ),
                Div(
                    Field('apellidos'),
                    css_class='col-6',
                ),
                Div(
                    Field('nif'),
                    css_class='col-3',
                ),
                css_class='row',
            ),
            Div(
                Div(
                    Field('email'),
                    css_class='col-12',
                ),
                css_class='row',
            ),
        )


# UD4.3a: formulario compartido para crear y actualizar facturas.
class FacturaForm(forms.ModelForm):
    class Meta:
        model = Factura
        fields = ['cliente', 'numero_factura', 'concepto', 'fecha', 'total']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(FacturaForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4d
        self.helper.layout = Layout(
            Div(
                Div(
                    Field('cliente'),
                    css_class='col-12',
                ),
                css_class='row',
            ),
            Div(
                Div(
                    Field('numero_factura'),
                    css_class='col-4',
                ),
                Div(
                    Field('fecha'),
                    css_class='col-4',
                ),
                Div(
                    Field('total'),
                    css_class='col-4',
                ),
                css_class='row',
            ),
            Div(
                Div(
                    Field('concepto'),
                    css_class='col-12',
                ),
                css_class='row',
            ),
        )

    # UD4.3b
    # Comprobar que el total de la factura sea mayor que cero.
    def clean_total(self):
        total = self.cleaned_data['total']

        if total <= 0:
            raise ValidationError(
                'El total de la factura debe ser mayor que cero.'
            )

        return total

# UD4.3a: formulario compartido para crear y actualizar cobros.
class CobroForm(forms.ModelForm):
    class Meta:
        model = Cobro
        fields = ['factura', 'fecha', 'importe']

    # UD4.4c
    def __init__(self, *args, **kwargs):
        super(CobroForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)
        self.helper.form_tag = False

        # UD4.4d
        self.helper.layout = Layout(
            Div(
                Div(
                    Field('factura'),
                    css_class='col-12',
                ),
                css_class='row',
            ),
            Div(
                Div(
                    Field('fecha'),
                    css_class='col-6',
                ),
                Div(
                    Field('importe'),
                    css_class='col-6',
                ),
                css_class='row',
            ),
        )

    # UD4.3b

    def clean_importe(self):
        importe = self.cleaned_data['importe']

        if importe <= 0:
            raise ValidationError(
                'El importe del cobro debe ser mayor que cero.'
            )

        return importe