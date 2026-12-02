from django.contrib import admin
# 5.1e: Registrar MyUser en el administrador de Django.
from django.contrib import admin
from .models import MyUser


# 5.1e: Registrar MyUser en el administrador de Django.
@admin.register(MyUser)
class MyUserAdmin(admin.ModelAdmin):
    pass
