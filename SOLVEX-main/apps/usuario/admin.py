from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from django.utils.html import format_html

Usuario = get_user_model()

# Verificar si el modelo ya está registrado
if Usuario in admin.site._registry:
    admin.site.unregister(Usuario)


# ==============================================================================
# ACCIONES PERSONALIZADAS (Admin Actions)
# ==============================================================================

def activar_usuarios(modeladmin, request, queryset):
    contador = queryset.update(is_active=True)
    modeladmin.message_user(request, f'{contador} usuario(s) activado(s) correctamente.')
activar_usuarios.short_description = 'Activar usuarios seleccionados'
activar_usuarios.allowed_permissions = ('change',)


def desactivar_usuarios(modeladmin, request, queryset):
    contador = queryset.update(is_active=False)
    modeladmin.message_user(request, f'{contador} usuario(s) desactivado(s) correctamente.')  
desactivar_usuarios.short_description = 'Desactivar usuarios seleccionados'
desactivar_usuarios.allowed_permissions = ('change',)


# ==============================================================================
# FILTRO PERSONALIZADO PARA ROL
# ==============================================================================

class RolFilter(admin.SimpleListFilter):
    title = 'Rol'
    parameter_name = 'rol'

    def lookups(self, request, model_admin):
        return Usuario.ROLE_CHOICES

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(rol=self.value())
        return queryset


# ==============================================================================
# FILTRO PERSONALIZADO PARA ESTADO (is_active)
# ==============================================================================

class EstadoUsuarioFilter(admin.SimpleListFilter):
    title = 'Estado'
    parameter_name = 'is_active'

    def lookups(self, request, model_admin):
        return (
            ('activos', 'Solo Activos'),
            ('inactivos', 'Solo Inactivos'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'activos':
            return queryset.filter(is_active=True)
        if self.value() == 'inactivos':
            return queryset.filter(is_active=False)
        return queryset


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    actions = [activar_usuarios, desactivar_usuarios]

    list_display = ('username', 'nombre', 'cargo', 'rol','colorear_activo')
    list_filter = (RolFilter, EstadoUsuarioFilter, 'cargo', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email', 'nombre', 'id_usuario','cargo','area_agencia','rol')

    ordering = ('username',)

    def colorear_activo(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="color: #28a745; font-weight: bold;">● Activo</span>'
            )
        return format_html(
            '<span style="color: #dc3545; font-weight: bold;">● Inactivo</span>'
        )
    colorear_activo.short_description = 'Estado'
    colorear_activo.admin_order_field = 'is_active'

    filter_horizontal = ('categoria',)

    fieldsets = (
        ('Información Personal', {
            'fields': ('username', 'password', 'nombre', 'email', 'id_usuario', 'cargo', 'area_agencia'),
            'description': 'Datos básicos del usuario.'
        }),
        ('Roles y Acceso', {
            'fields': ('rol', 'categoria', 'debe_cambiar_contrasena'),
            'description': 'Define el rol y las categorías de soporte del usuario. Presiona Ctrl+Click (o Cmd+Click) para seleccionar múltiples.'
        }),
        ('Permisos de Django', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'description': 'Control de acceso al panel de administración de Django.'
        }),
        ('Fechas', {
            'fields': ('last_login', 'date_joined'),
        }),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'nombre', 'email', 'rol', 'categoria', 'id_usuario', 'cargo', 'area_agencia', 'debe_cambiar_contrasena', 'is_staff', 'is_active'),
        }),
    )