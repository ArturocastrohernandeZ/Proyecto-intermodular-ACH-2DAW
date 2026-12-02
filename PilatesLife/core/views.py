# 5.3d: Importar el decorador de autenticación y su adaptador para métodos.
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib.auth.mixins import PermissionRequiredMixin
# UD4.2a: vistas genéricas para crear, actualizar y eliminar.
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView
# UD4.2a: resolución de la redirección al panel.
from django.urls import reverse_lazy
# UD4.2a: modelos gestionados por las vistas de core.
from .models import Actividad, Categoria, Profesor, Reserva, SesionClase, Notificacion
# UD4.2d: mixin que incorpora las variables de la plantilla al contexto.
from common.mixins import FormularioContextMixin
# UD4.2e: mixin que proporciona el contexto de confirmación de borrado.
from common.mixins import BorradoContextMixin
# UD4.2f: gestión de errores por dependencias durante el borrado.
from common.mixins import DependenciasBorradoMixin
# UD4.2h: validaciones compartidas para crear y actualizar reservas.
from .mixins import ReservaMixin
# UD4.2i: importar la ordenación compartida de las listas.
from common.mixins import OrdenacionMixin
# UD4.3a: formularios para las vistas de creación y actualización.
from .forms import (
    ActividadForm,
    CategoriaForm,
    ProfesorForm,
    SesionClaseForm,
    ReservaForm,
    NotificacionForm,
)
# UD4.4a
from django.contrib.messages.views import SuccessMessageMixin

# UD3.7a: muestra el detalle de una actividad.
# UD4.2i: restaurar la vista de detalle durante la modificación de las listas.
class ActividadDetailView(DetailView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Actividad
    template_name = "core/actividad_detail.html"

# UD3.7a: muestra la lista de actividades.
# UD4.2i: 

class ActividadListView(OrdenacionMixin, ListView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Actividad
    template_name = "core/actividad_list.html"
    # UD3.8b: muestra cinco actividades por página.
    paginate_by = 5

# UD3.7a: muestra la lista de categorías.
# UD4.2i
class CategoriaListView(OrdenacionMixin, ListView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Categoria
    template_name = "core/categoria_list.html"
    # UD3.8b: muestra cinco categorías por página.
    paginate_by = 5


# UD3.7a: muestra el detalle de una categoría.
class CategoriaDetailView(DetailView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Categoria
    template_name = "core/categoria_detail.html"


# UD3.7a: muestra la lista de profesores.
# UD4.2i
class ProfesorListView(OrdenacionMixin, ListView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Profesor
    template_name = "core/profesor_list.html"
    # UD3.8b: muestra cinco profesores por página.
    paginate_by = 5


# UD3.7a: muestra el detalle de un profesor.
class ProfesorDetailView(DetailView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Profesor
    template_name = "core/profesor_detail.html"


# UD3.7a: muestra la lista de sesiones de clase.
# UD4.2i
class SesionClaseListView(OrdenacionMixin, ListView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = SesionClase
    template_name = "core/sesionclase_list.html"
    # UD3.8b: muestra cinco sesiones por página.
    paginate_by = 5

# UD3.7a: muestra el detalle de una sesión de clase.
class SesionClaseDetailView(DetailView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = SesionClase
    template_name = "core/sesionclase_detail.html"


# UD3.7a: muestra las reservas a usuarios con permiso.
# UD4.2i: incorporar la ordenación manteniendo el control de permisos.
class ReservaListView(PermissionRequiredMixin, OrdenacionMixin, ListView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    permission_required = "core.view_reserva"
    raise_exception = True
    model = Reserva
    template_name = "core/reserva_list.html"
    # UD3.8b: muestra cinco reservas por página.
    paginate_by = 5


# UD3.7a: muestra una reserva a usuarios con permiso.
class ReservaDetailView(PermissionRequiredMixin, DetailView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    permission_required = "core.view_reserva"
    raise_exception = True
    model = Reserva
    template_name = "core/reserva_detail.html"

# UD4.2a: creación de actividades.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear una actividad.
class ActividadCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Actividad

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear actividad'
    titulo_actualizacion = 'Actualizar actividad'
    url_borrado = 'actividad_delete'

    # UD4.3a: formulario de actividades.
    form_class = ActividadForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Actividad '{}' creada correctamente.".format(str(self.object))


# UD4.2a: actualización de actividades.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar una actividad.
class ActividadUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Actividad

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear actividad'
    titulo_actualizacion = 'Actualizar actividad'
    url_borrado = 'actividad_delete'

    # UD4.3a: formulario de actividades.
    form_class = ActividadForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Actividad '{}' actualizada correctamente.".format(str(self.object))

# UD4.2a: eliminación de actividades.
# UD4.2e: confirmación de borrado de actividades.
# UD4.2f: gestión de dependencias al eliminar actividades.
class ActividadDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Actividad
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar actividad'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta actividad'


# UD4.2a: creación de categorías.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear una categoría.
class CategoriaCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Categoria

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear categoría'
    titulo_actualizacion = 'Actualizar categoría'
    url_borrado = 'categoria_delete'

    # UD4.3a: formulario de categorías.
    form_class = CategoriaForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Categoría '{}' creada correctamente.".format(str(self.object))

# UD4.2a: actualización de categorías.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar una categoría.
class CategoriaUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Categoria

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear categoría'
    titulo_actualizacion = 'Actualizar categoría'
    url_borrado = 'categoria_delete'

    # UD4.3a: formulario de categorías.
    form_class = CategoriaForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Categoría '{}' actualizada correctamente.".format(str(self.object))

# UD4.2a: eliminación de categorías.
# UD4.2e: confirmación de borrado de categorías.
# UD4.2f: gestión de dependencias al eliminar categorías.
class CategoriaDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Categoria
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar categoría'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta categoría'


# UD4.2a: creación de profesores.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear un profesor.
class ProfesorCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Profesor

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear profesor'
    titulo_actualizacion = 'Actualizar profesor'
    url_borrado = 'profesor_delete'

    # UD4.3a: formulario de profesores.
    form_class = ProfesorForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Profesor '{}' creado correctamente.".format(str(self.object))

# UD4.2a: actualización de profesores.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar un profesor.
class ProfesorUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Profesor

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear profesor'
    titulo_actualizacion = 'Actualizar profesor'
    url_borrado = 'profesor_delete'

    # UD4.3a: formulario de profesores.
    form_class = ProfesorForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Profesor '{}' actualizado correctamente.".format(str(self.object))

# UD4.2a: eliminación de profesores.
# UD4.2e: confirmación de borrado de profesores.
# UD4.2f: gestión de dependencias al eliminar profesores.
class ProfesorDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Profesor
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar profesor'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar este profesor'


# UD4.2a: creación de sesiones de clase.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear una sesión de clase.
class SesionClaseCreateView(SuccessMessageMixin, FormularioContextMixin, CreateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = SesionClase

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear sesión de clase'
    titulo_actualizacion = 'Actualizar sesión de clase'
    url_borrado = 'sesionclase_delete'

    # UD4.3a: formulario de sesiones de clase.
    form_class = SesionClaseForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Sesión de clase '{}' creada correctamente.".format(str(self.object))


# UD4.2a: actualización de sesiones de clase.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar una sesión de clase.
class SesionClaseUpdateView(SuccessMessageMixin, FormularioContextMixin, UpdateView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = SesionClase

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear sesión de clase'
    titulo_actualizacion = 'Actualizar sesión de clase'
    url_borrado = 'sesionclase_delete'

    # UD4.3a: formulario de sesiones de clase.
    form_class = SesionClaseForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Sesión de clase '{}' actualizada correctamente.".format(str(self.object))

# UD4.2a: eliminación de sesiones de clase.
# UD4.2e: confirmación de borrado de sesiones de clase.
# UD4.2f: gestión de dependencias al eliminar sesiones.
class SesionClaseDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = SesionClase
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar sesión de clase'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta sesión de clase'


# UD4.2a: creación de reservas.
# UD4.2d: contexto compartido del formulario.
# UD4.2h: validaciones del estado de la sesión y del aforo.
# UD4.4a: mensaje de éxito al crear una reserva.
class ReservaCreateView(
    ReservaMixin,
    SuccessMessageMixin,
    FormularioContextMixin,
    CreateView,
):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Reserva

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear reserva'
    titulo_actualizacion = 'Actualizar reserva'
    url_borrado = 'reserva_delete'

    # UD4.3a: formulario de reservas.
    form_class = ReservaForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Reserva '{}' creada correctamente.".format(str(self.object))


# UD4.2a: actualización de reservas.
# UD4.2d: contexto compartido del formulario.
# UD4.2h: validaciones del estado de la sesión y del aforo.
# UD4.4a: mensaje de éxito al actualizar una reserva.
class ReservaUpdateView(
    ReservaMixin,
    SuccessMessageMixin,
    FormularioContextMixin,
    UpdateView,
):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Reserva

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear reserva'
    titulo_actualizacion = 'Actualizar reserva'
    url_borrado = 'reserva_delete'

    # UD4.3a: formulario de reservas.
    form_class = ReservaForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Reserva '{}' actualizada correctamente.".format(str(self.object))

# UD4.2a: eliminación de reservas.
# UD4.2e: confirmación de borrado de reservas.
# UD4.2f: gestión de dependencias al eliminar reservas.
class ReservaDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Reserva
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar reserva'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta reserva'


# UD4.2a: creación de notificaciones.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al crear una notificación.
class NotificacionCreateView(
    SuccessMessageMixin,
    FormularioContextMixin,
    CreateView,
):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Notificacion

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear notificación'
    titulo_actualizacion = 'Actualizar notificación'
    url_borrado = 'notificacion_delete'

    # UD4.3a: formulario de notificaciones.
    form_class = NotificacionForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Notificación '{}' creada correctamente.".format(str(self.object))


# UD4.2a: actualización de notificaciones.
# UD4.2d: contexto compartido del formulario.
# UD4.4a: mensaje de éxito al actualizar una notificación.
class NotificacionUpdateView(
    SuccessMessageMixin,
    FormularioContextMixin,
    UpdateView,
):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Notificacion

    # UD4.2c: títulos y ruta de borrado.
    titulo_creacion = 'Crear notificación'
    titulo_actualizacion = 'Actualizar notificación'
    url_borrado = 'notificacion_delete'

    # UD4.3a: formulario de notificaciones.
    form_class = NotificacionForm

    template_name = 'common/base_create_update.html'
    success_url = reverse_lazy('panel')

    # UD4.4a
    def get_success_message(self, cleaned_data):
        return "Notificación '{}' actualizada correctamente.".format(str(self.object))

# UD4.2a: eliminación de notificaciones.
# UD4.2e: confirmación de borrado de notificaciones.
# UD4.2f: gestión de dependencias al eliminar notificaciones.
class NotificacionDeleteView(DependenciasBorradoMixin, BorradoContextMixin, DeleteView):
    # 5.3d: Exigir autenticación antes de atender esta vista de core.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)

    model = Notificacion
    template_name = 'common/base_confirm_delete.html'
    success_url = reverse_lazy('panel')
    titulo = 'Eliminar notificación'
    mensaje_confirmación = '¿Está seguro de que quiere eliminar esta notificación'