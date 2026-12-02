# UD4.2h: mensajes y modelo utilizados en las validaciones de reservas.
from django.contrib import messages
from .models import Reserva


# UD4.2h: validaciones compartidas de estado de sesión y aforo.
class ReservaMixin(object):
    def form_valid(self, form):
        reserva_actual = form.instance

        # UD4.2h: comprobar que la reserva actual esté confirmada mediante su código de estado.
        if reserva_actual.estado.codigo == 'confirmada':

            # UD4.2h: confirmar reservas solo en sesiones cuyo código de estado sea programada.
            if reserva_actual.sesion.estado.codigo != 'programada':
                messages.error(
                    self.request,
                    'Solo se pueden confirmar reservas en sesiones programadas.'
                )
                return super(ReservaMixin, self).form_invalid(form)

            # UD4.2h: calcular las plazas ocupadas incluyendo esta reserva.
            total_reservas = 1
            reservas = Reserva.objects.filter(sesion=reserva_actual.sesion)
            # https://docs.djangoproject.com/en/5.2/ref/models/querysets/#when-querysets-are-evaluated
            for reserva in reservas:
                # UD4.2h: contar únicamente las reservas cuyo código de estado sea confirmada.
                if reserva.estado.codigo == 'confirmada':
                    #https://docs.djangoproject.com/en/5.2/ref/models/instances/#django.db.models.Model.pk
                    if reserva.pk != reserva_actual.pk:
                        total_reservas += 1

            # UD4.2h: impedir que las reservas confirmadas superen el aforo.
            if total_reservas > reserva_actual.sesion.aforo:
                messages.error(
                    self.request,
                    'No se puede confirmar la reserva porque se supera '
                    'el aforo de la sesión.'
                )
                return super(ReservaMixin, self).form_invalid(form)

        return super(ReservaMixin, self).form_valid(form)
