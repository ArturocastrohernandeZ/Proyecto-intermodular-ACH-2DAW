"""
URL configuration for PilatesLife project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from billing import views as billing_views
from common import views as common_views
# UD4.2b: vistas de core utilizadas por las nuevas rutas.
from core import views as core_views
# 5.2b: Importar la vista del formulario de inicio de sesión.
from usuarios.views import LoginFormView
# 5.2c: Importar la vista de cierre de sesión de Django.
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    # UD3.8b: rutas necesarias para las listas paginadas de billing y el panel.
    path('panel/', common_views.PanelView.as_view(), name='panel'),
    path('cliente_list/', billing_views.ClienteListView.as_view(), name='cliente_list'),
    path('cliente_detail/<int:pk>/', billing_views.ClienteDetailView.as_view(), name='cliente_detail'),
    path('factura_list/', billing_views.FacturaListView.as_view(), name='factura_list'),
    path('factura_detail/<int:pk>/', billing_views.FacturaDetailView.as_view(), name='factura_detail'),
    path('cobro_list/', billing_views.CobroListView.as_view(), name='cobro_list'),
    path('cobro_detail/<int:pk>/', billing_views.CobroDetailView.as_view(), name='cobro_detail'),
    # UD3.7b: conecta las rutas de core.
    path('clases/', include('core.urls')),
    
    # UD4.2b: creación, actualización y eliminación de clientes.
    path('cliente_create/', billing_views.ClienteCreateView.as_view(), name='cliente_create'),
    path('cliente_update/<int:pk>/', billing_views.ClienteUpdateView.as_view(), name='cliente_update'),
    path('cliente_delete/<int:pk>/', billing_views.ClienteDeleteView.as_view(), name='cliente_delete'),

    # UD4.2b: creación, actualización y eliminación de facturas.
    path('factura_create/', billing_views.FacturaCreateView.as_view(), name='factura_create'),
    path('factura_update/<int:pk>/', billing_views.FacturaUpdateView.as_view(), name='factura_update'),
    path('factura_delete/<int:pk>/', billing_views.FacturaDeleteView.as_view(), name='factura_delete'),

    # UD4.2b: creación, actualización y eliminación de cobros.
    path('cobro_create/', billing_views.CobroCreateView.as_view(), name='cobro_create'),
    path('cobro_update/<int:pk>/', billing_views.CobroUpdateView.as_view(), name='cobro_update'),
    path('cobro_delete/<int:pk>/', billing_views.CobroDeleteView.as_view(), name='cobro_delete'),

    # UD4.2b: creación, actualización y eliminación de actividades.
    path('clases/actividades/create/', core_views.ActividadCreateView.as_view(), name='actividad_create'),
    path('clases/actividades/<int:pk>/update/', core_views.ActividadUpdateView.as_view(), name='actividad_update'),
    path('clases/actividades/<int:pk>/delete/', core_views.ActividadDeleteView.as_view(), name='actividad_delete'),

    # UD4.2b: creación, actualización y eliminación de categorías.
    path('clases/categorias/create/', core_views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('clases/categorias/<int:pk>/update/', core_views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('clases/categorias/<int:pk>/delete/', core_views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # UD4.2b: creación, actualización y eliminación de profesores.
    path('clases/profesores/create/', core_views.ProfesorCreateView.as_view(), name='profesor_create'),
    path('clases/profesores/<int:pk>/update/', core_views.ProfesorUpdateView.as_view(), name='profesor_update'),
    path('clases/profesores/<int:pk>/delete/', core_views.ProfesorDeleteView.as_view(), name='profesor_delete'),

    # UD4.2b: creación, actualización y eliminación de sesiones de clase.
    path('clases/sesiones/create/', core_views.SesionClaseCreateView.as_view(), name='sesionclase_create'),
    path('clases/sesiones/<int:pk>/update/', core_views.SesionClaseUpdateView.as_view(), name='sesionclase_update'),
    path('clases/sesiones/<int:pk>/delete/', core_views.SesionClaseDeleteView.as_view(), name='sesionclase_delete'),

    # UD4.2b: creación, actualización y eliminación de reservas.
    path('clases/reservas/create/', core_views.ReservaCreateView.as_view(), name='reserva_create'),
    path('clases/reservas/<int:pk>/update/', core_views.ReservaUpdateView.as_view(), name='reserva_update'),
    path('clases/reservas/<int:pk>/delete/', core_views.ReservaDeleteView.as_view(), name='reserva_delete'),

    # UD4.2b: creación, actualización y eliminación de notificaciones.
    path('clases/notificaciones/create/', core_views.NotificacionCreateView.as_view(), name='notificacion_create'),
    path('clases/notificaciones/<int:pk>/update/', core_views.NotificacionUpdateView.as_view(), name='notificacion_update'),
    path('clases/notificaciones/<int:pk>/delete/', core_views.NotificacionDeleteView.as_view(), name='notificacion_delete'),

    # 5.2b: Mostrar y procesar el login mediante una vista basada en clase.
    path('login/', LoginFormView.as_view(), name='login'),

    # 5.2c: Cerrar la sesión cuando se reciba una petición POST.
    path('logout/', LogoutView.as_view(), name='logout'),

    # 5.4e: Incorporar las rutas de autenticación y recuperación de Allauth.
    path('accounts/', include('allauth.urls')),
]

# UD3.2e: servir archivos multimedia durante el desarrollo.
if settings.DEBUG:
    urlpatterns += static( settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
