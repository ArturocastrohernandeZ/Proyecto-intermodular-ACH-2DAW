from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView

from .models import Cliente, Cobro, Factura
# UD4.2a: resolución de las URLs de redirección.
from django.urls import reverse_lazy
# UD4.2d: mixin que incorpora las variables de la plantilla al contexto.
from common.mixins import FormularioContextMixin
# UD4.2e: mixin que proporciona el contexto de confirmación de borrado.
from common.mixins import BorradoContextMixin
# UD4.2f: gestión de errores por dependencias durante el borrado.
from common.mixins import DependenciasBorradoMixin
# UD4.2g: validación compartida del importe acumulado de los cobros.
from .mixins import CobroMixin
# UD4.2i: incorporar el mixin de ordenación a las listas.
from common.mixins import OrdenacionMixin
# UD4.3a: formularios utilizados en las vistas de creación y actualización.
from .forms import ClienteForm, FacturaForm, CobroForm
# UD4.4a
from django.contrib.messages.views import SuccessMessageMixin
# 5.3c: Importar el decorador de autenticación y su adaptador para métodos.
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator



# UD3.8b: lista paginada de clientes.
# UD4.2i.
class ClienteListView(OrdenacionMixin, ListView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cliente
    template_name = "billing/cliente_list.html"
    paginate_by = 5


# UD3.8b: detalle enlazado desde la lista de clientes.
class ClienteDetailView(DetailView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cliente
    template_name = "billing/cliente_detail.html"


# UD3.8b: lista paginada de facturas.
# UD4.2i:
class FacturaListView(OrdenacionMixin, ListView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Factura
    template_name = "billing/factura_list.html"
    paginate_by = 5


# UD3.8b: detalle enlazado desde la lista de facturas.
class FacturaDetailView(DetailView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Factura
    template_name = "billing/factura_detail.html"

# UD3.8b: lista paginada de cobros.
# UD4.2i: 
class CobroListView(OrdenacionMixin, ListView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cobro
    template_name = "billing/cobro_list.html"
    paginate_by = 5


# UD3.8b: detalle enlazado desde la lista de cobros.
class CobroDetailView(DetailView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cobro
    template_name = "billing/cobro_detail.html"

# UD4.2a: creación de clientes.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito con la representación textual del cliente.
class ClienteCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cliente

    # UD4.3a: formulario de clientes.
    form_class = ClienteForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear cliente'
    titulo_actualizacion = 'Actualizar cliente'
    url_borrado = 'cliente_delete'

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Cliente '{}' creado correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización del cliente.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cliente_update', kwargs={'pk': object.id})


# UD4.2a: actualización de clientes.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito con la representación textual del cliente.
class ClienteUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cliente

    # UD4.3a: formulario de clientes.
    form_class = ClienteForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear cliente'
    titulo_actualizacion = 'Actualizar cliente'
    url_borrado = 'cliente_delete'

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Cliente '{}' actualizado correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización del cliente.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cliente_update', kwargs={'pk': object.id})

    
# UD4.2a: eliminación de clientes.
# UD4.2e: confirmación de borrado de clientes.
# UD4.2f: gestión de dependencias al eliminar clientes.
class ClienteDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cliente
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('cliente_list')
    titulo = 'Eliminar cliente'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar este cliente'


# UD4.2a: creación de facturas.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear una factura.
class FacturaCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Factura

    # UD4.3a: formulario de facturas.
    form_class = FacturaForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear factura'
    titulo_actualizacion = 'Actualizar factura'
    url_borrado = 'factura_delete'

    # UD4.4a:
    def get_success_message(self, cleaned_data):
        return "Factura '{}' creada correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización de la factura.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('factura_update', kwargs={'pk': object.id})


# UD4.2a: actualización de facturas.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar una factura.
class FacturaUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Factura

    # UD4.3a: formulario de facturas.
    form_class = FacturaForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear factura'
    titulo_actualizacion = 'Actualizar factura'
    url_borrado = 'factura_delete'

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Factura '{}' actualizada correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización de la factura.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('factura_update', kwargs={'pk': object.id})


# UD4.2a: eliminación de facturas.
# UD4.2e: confirmación de borrado de facturas.
# UD4.2f: gestión de dependencias al eliminar facturas.
class FacturaDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Factura
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('factura_list')
    titulo = 'Eliminar factura'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta factura'

# UD4.2a: creación de cobros.
# UD4.2d: contexto compartido del formulario.
# UD4.2g: validación del importe acumulado.
# UD4.4a: mensaje de éxito al crear un cobro.
class CobroCreateView(
    CobroMixin,
    SuccessMessageMixin,
    FormularioContextMixin,
    CreateView,
):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cobro

    # UD4.3a: formulario de cobros.
    form_class = CobroForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear cobro'
    titulo_actualizacion = 'Actualizar cobro'
    url_borrado = 'cobro_delete'

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Cobro '{}' creado correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización del cobro.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cobro_update', kwargs={'pk': object.id})

# UD4.2a: actualización de cobros.
# UD4.2d: contexto compartido del formulario.
# UD4.2g: validación del importe acumulado.
# UD4.4a: mensaje de éxito al actualizar un cobro.
class CobroUpdateView(
    CobroMixin,
    SuccessMessageMixin,
    FormularioContextMixin,
    UpdateView,
):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cobro

    # UD4.3a: formulario de cobros.
    form_class = CobroForm

    template_name = 'common/base_create_update.html'

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear cobro'
    titulo_actualizacion = 'Actualizar cobro'
    url_borrado = 'cobro_delete'

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Cobro '{}' actualizado correctamente.".format(str(self.object))

    # UD4.2a: redirección a la actualización del cobro.
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cobro_update', kwargs={'pk': object.id})


# UD4.2a: eliminación de cobros.
# UD4.2e: confirmación de borrado de cobros.
# UD4.2f: gestión de dependencias al eliminar cobros.
class CobroDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3c: Exigir autenticación antes de atender esta vista de facturación.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)
    model = Cobro
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('cobro_list')
    titulo = 'Eliminar cobro'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar este cobro'