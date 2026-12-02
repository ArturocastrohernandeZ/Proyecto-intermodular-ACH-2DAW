from django.contrib.auth.views import LoginView

# 5.2b: Permitir la redirección al panel.
from django.shortcuts import redirect


# 5.2b: Utilizar la vista de Django para gestionar el inicio de sesión.
class LoginFormView(LoginView):
    # Indicar qué plantilla mostrará el formulario.
    template_name = 'usuarios/login.html'

    # 5.2b: Redirigir al panel si el usuario ya tiene sesión iniciada.
    def dispatch(self, request, *args, **kwargs):
        # Comprobar si el usuario de la petición está autenticado.
        if request.user.is_authenticated:
            return redirect('panel')

        # Continuar con LoginView si el usuario no está autenticado.
        return super().dispatch(request, *args, **kwargs)

    # 5.2b: Añadir el título a los datos que recibe la plantilla.
    def get_context_data(self, **kwargs):
        # Conservar los datos de LoginView, incluido el formulario.
        context = super().get_context_data(**kwargs)
        context['title'] = 'Iniciar sesión'
        return context