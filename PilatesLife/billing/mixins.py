# UD4.2g: mensajes y modelo utilizados en la validación de cobros.
from django.contrib import messages
from .models import Cobro


# UD4.2g: validación compartida para crear y actualizar cobros.
class CobroMixin(object):
    def form_valid(self, form):
        cobro_actual = form.instance
        total_cobrado = cobro_actual.importe

        cobros = Cobro.objects.filter(factura=cobro_actual.factura)
        # https://docs.djangoproject.com/en/5.2/ref/models/querysets/#when-querysets-are-evaluated
        for cobro in cobros:
            # https://docs.djangoproject.com/en/5.2/ref/models/instances/#django.db.models.Model.pk
            if cobro.pk != cobro_actual.pk:
                total_cobrado += cobro.importe

        if total_cobrado > cobro_actual.factura.total:
            messages.error(
                self.request,
                'La suma de los cobros supera el importe total de la factura.'
            )
            return super(CobroMixin, self).form_invalid(form)

        return super(CobroMixin, self).form_valid(form)