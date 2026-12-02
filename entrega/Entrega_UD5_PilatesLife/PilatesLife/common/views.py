from django.views.generic import TemplateView

# 5.3b: Importar la comprobación de autenticación y el adaptador para métodos.
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator


# UD3.7a: muestra el panel enlazado desde la plantilla base.
class PanelView(TemplateView):
    template_name = "common/panel.html"

    # 5.3b: Exigir autenticación antes de atender las peticiones al panel.
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        # Continuar con la vista cuando el usuario está autenticado.
        return super().dispatch(request, *args, **kwargs)