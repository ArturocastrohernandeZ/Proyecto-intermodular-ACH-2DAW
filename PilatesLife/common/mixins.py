# UD4.2f: mensajes, error de dependencias y redirección.
from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.http import HttpResponseRedirect
from django.urls import reverse


# UD4.2d: contexto compartido para formularios de creación y actualización.
class FormularioContextMixin(object):
    def get_context_data(self, **kwargs):
        context = super(FormularioContextMixin, self).get_context_data(**kwargs)
        context['titulo_creacion'] = self.titulo_creacion
        context['titulo_actualizacion'] = self.titulo_actualizacion
        context['url_borrado'] = self.url_borrado
        return context

# UD4.2e: contexto compartido para las plantillas de confirmación de borrado.
class BorradoContextMixin(object):
    # https://docs.djangoproject.com/en/5.2/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data
    def get_context_data(self, **kwargs):
        context = super(BorradoContextMixin, self).get_context_data(**kwargs)
        context['titulo'] = self.titulo
        context['mensaje_confirmación'] = self.mensaje_confirmación
        return context

# UD4.2f: gestión de dependencias protegidas al eliminar objetos.
class DependenciasBorradoMixin(object):
    def form_valid(self, form):
        try:
            # https://docs.djangoproject.com/en/5.2/releases/4.0/#generic-views
            return super(DependenciasBorradoMixin, self).form_valid(form)
        # https://docs.djangoproject.com/en/5.2/ref/exceptions/#django.db.models.ProtectedError
        except ProtectedError:
            
            messages.error(
                self.request,
                "No se puede eliminar '{}': tiene registros relacionados. "
                "Elimine primero esas dependencias.".format(str(self.object))
            )
            return HttpResponseRedirect(reverse('panel'))


# UD4.2i: ordenación de las listas mediante un parámetro de consulta.
class OrdenacionMixin(object):
    # https://docs.djangoproject.com/en/5.2/topics/class-based-views/generic-display/#dynamic-filtering
    def get_queryset(self):
        queryset = super(OrdenacionMixin, self).get_queryset()
        # https://docs.djangoproject.com/en/5.2/ref/request-response/#django.http.QueryDict.get
        ordering = self.request.GET.get('ordering')

        # https://docs.djangoproject.com/en/5.2/ref/models/querysets/#order-by
        if ordering == 'asc':
            queryset = queryset.order_by('id')
        elif ordering == 'desc':
            queryset = queryset.order_by('-id')

        return queryset