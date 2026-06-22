from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Tickets, Ticket_comentarios,
    AgenciaCorresponsal, AreaAdministrativa
)


# ==============================================================================
# ACCIONES PERSONALIZADAS (Admin Actions)
# ==============================================================================

def activar_registros(modeladmin, request, queryset):
    contador = queryset.update(activo=True)
    modeladmin.message_user(request, f'{contador} registro(s) activado(s) correctamente.')
activar_registros.short_description = 'Activar registros seleccionados'
activar_registros.allowed_permissions = ('change',)


def desactivar_registros(modeladmin, request, queryset):
    contador = queryset.update(activo=False)
    modeladmin.message_user(request, f'{contador} registro(s) desactivado(s) correctamente.')
desactivar_registros.short_description = 'Desactivar registros seleccionados'
desactivar_registros.allowed_permissions = ('change',)


# ==============================================================================
# FILTRO ACTIVO/INACTIVO
# ==============================================================================

class EstadoActivoFilter(admin.SimpleListFilter):
    title = 'Estado'
    parameter_name = 'activo'

    def lookups(self, request, model_admin):
        return (
            ('activos', 'Solo Activos'),
            ('inactivos', 'Solo Inactivos'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'activos':
            return queryset.filter(activo=True)
        if self.value() == 'inactivos':
            return queryset.filter(activo=False)
        return queryset


# ==============================================================================
# MIXIN PARA SOFT-DELETE
# ==============================================================================

class SoftDeleteMixin:
    """Mixin que agrega indicador visual de activo/inactivo + acciones."""
    actions = [activar_registros, desactivar_registros]

    def colorear_activo(self, obj):
        if obj.activo:
            return format_html(
                '<span style="color: #28a745; font-weight: bold;">● Activo</span>'
            )
        return format_html(
            '<span style="color: #dc3545; font-weight: bold;">● Inactivo</span>'
        )
    colorear_activo.short_description = 'Estado'
    colorear_activo.admin_order_field = 'activo'


# ==============================================================================
# ADMIN: AGENCIA / CORRESPONSAL
# ==============================================================================

@admin.register(AgenciaCorresponsal)
class AgenciaCorresponsalAdmin(SoftDeleteMixin, admin.ModelAdmin):
    list_display = ('nombre', 'colorear_activo')
    list_filter = (EstadoActivoFilter,)
    search_fields = ('nombre',)
    list_per_page = 20
    fieldsets = (
        (None, {
            'fields': ('nombre', 'activo'),
            'description': 'Registra las agencias o corresponsales externos.'
        }),
    )


# ==============================================================================
# ADMIN: ÁREA ADMINISTRATIVA
# ==============================================================================

@admin.register(AreaAdministrativa)
class AreaAdministrativaAdmin(SoftDeleteMixin, admin.ModelAdmin):
    list_display = ('nombre', 'colorear_activo')
    list_filter = (EstadoActivoFilter,)
    search_fields = ('nombre',)
    list_per_page = 20
    fieldsets = (
        (None, {
            'fields': ('nombre', 'activo'),
            'description': 'Registra las áreas administrativas internas.'
        }),
    )


# ==============================================================================
# ADMIN: TICKETS
# ==============================================================================

@admin.register(Tickets)
class TicketsAdmin(admin.ModelAdmin):
    list_display = ('id', 'motivo', 'usuario', 'tipo_soporte', 'id_estado', 'id_prioridad')
    list_filter = ('id_estado', 'id_prioridad', 'tipo_soporte')
    search_fields = ('id', 'motivo', 'usuario__username', 'usuario__nombre')
    list_per_page = 25
    date_hierarchy = 'fecha_creacion'
    readonly_fields = ('fecha_creacion', 'fecha_asignacion', 'fecha_cierre')
    fieldsets = (
        ('Información General', {
            'fields': ('usuario', 'tipo_soporte', 'id_prioridad', 'motivo', 'detalle'),
            'description': 'Datos principales del ticket.'
        }),
        ('Áreas Relacionadas', {
            'fields': ('agencia_corresponsal', 'administrativa'),
            'description': 'Selecciona una agencia o un área administrativa (son excluyentes).'
        }),
        ('Estado y Asignación', {
            'fields': ('id_estado', 'asignado_a', 'motivo_cierre'),
            'description': 'Control de estado y asignación del ticket.'
        }),
        ('Fechas', {
            'fields': ('fecha_creacion', 'fecha_asignacion', 'fecha_cierre'),
        }),
    )


# ==============================================================================
# ADMIN: COMENTARIOS DE TICKET
# ==============================================================================

@admin.register(Ticket_comentarios)
class TicketComentariosAdmin(admin.ModelAdmin):
    list_display = ('id_comment', 'id_ticket', 'autor', 'hora_comentario', 'resumen_comentario')
    search_fields = ('detalle_comentario', 'autor__username')
    list_filter = ('hora_comentario',)
    list_per_page = 25
    readonly_fields = ('hora_comentario',)
    date_hierarchy = 'hora_comentario'
    fieldsets = (
        (None, {
            'fields': ('id_ticket', 'autor', 'detalle_comentario', 'adjunto', 'hora_comentario'),
        }),
    )

    def resumen_comentario(self, obj):
        return obj.detalle_comentario[:80] + '...' if len(obj.detalle_comentario) > 80 else obj.detalle_comentario
    resumen_comentario.short_description = 'Comentario'
