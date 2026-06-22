# Plan de Ejecución: Modernización Dashboard + Soft Delete + Django Admin

## Objetivo

1. Modernizar la interfaz del dashboard (templates Django) con diseño limpio, profesional, moderno y responsivo.
2. Configurar la gestión de la base de datos vía Django Admin con CRUD completo y soft-delete (deshabilitación sin borrar).

---

## 1. Estrategia de UI/UX (Dashboard)

### Enfoque tecnológico

**Bootstrap 5 + CSS personalizado**

- **Bootstrap 5**: Framework maduro, responsivo, permite diseño limpio sin configuraciones complejas.
- **CSS personalizado**: Variables CSS para identidad visual del proyecto, sobreescritura de estilos Bootstrap para look & feel único.

### Jerarquía visual

```
┌─────────────────────────────────────────────┐
│  Header (logo + usuario + notificaciones)   │
├──────────┬──────────────────────────────────┤
│ Sidebar  │  Contenido principal             │
│ (nav)    │  ┌─────┐ ┌─────┐ ┌─────┐       │
│          │  │Card1│ │Card2│ │Card3│       │
│ Dashboard│  └─────┘ └─────┘ └─────┘       │
│ Tickets  │  ┌──────────────────────────┐   │
│ Reportes │  │  Tabla responsiva        │   │
│ Usuarios │  │  con datos               │   │
│          │  └──────────────────────────┘   │
└──────────┴──────────────────────────────────┘
```

- **Sidebar** izquierdo colapsable en mobile con íconos + texto
- **Cards** para métricas (tickets abiertos, en progreso, cerrados) con colores semánticos
- **Tablas responsivas** con `table-responsive` de Bootstrap
- **Tipografía**: Sistema de fuentes limpio (Inter o similar)

### Paleta de colores

```css
:root {
  --color-primary: #1a73e8;       /* Azul principal */
  --color-success: #28a745;       /* Verde - cerrado */
  --color-warning: #ffc107;       /* Amarillo - en progreso */
  --color-danger: #dc3545;        /* Rojo - abierto */
  --color-bg: #f8f9fa;            /* Fondo general */
  --color-sidebar: #1e293b;       /* Sidebar oscuro */
  --color-text: #212529;          /* Texto principal */
  --color-text-light: #6c757d;    /* Texto secundario */
  --color-border: #dee2e6;        /* Bordes */
  --color-card-bg: #ffffff;       /* Fondo tarjetas */
  --radius: 12px;                 /* Bordes redondeados */
  --shadow: 0 2px 8px rgba(0,0,0,0.08);
}
```

### Archivos a modificar

| Archivo | Cambio |
|---------|--------|
| `templates/base.html` | Layout base con sidebar, header, content block |
| `templates/admin/base_site.html` | Personalizar Django Admin |
| `static/css/dashboard.css` | Estilos personalizados del dashboard |
| `templates/admin/admin.html` | Refactorizar estructura con cards + sidebar |
| `templates/superadmin/superadmin_dashboard.html` | Refactorizar estructura |
| `templates/index.html` | Refactorizar |
| `templates/tickets.html` | Refactorizar |
| `templates/ticket_detail.html` | Refactorizar |
| `templates/admin/chat_admin.html` | Refactorizar |
| `templates/superadmin/superadmin_reportes.html` | Refactorizar |
| `templates/superadmin/reporte_template.html` | Refactorizar |
| `templates/usuario/cambiar_contrasena.html` | Refactorizar |

---

## 2. Estrategia de Backend (Django Admin)

### Modelos registrados

| Modelo | Admin Class | Características |
|--------|-------------|-----------------|
| `TipoSoporte` | `TipoSoporteAdmin` | SoftDeleteMixin, fieldset con descripción, filtro Estado |
| `MotivoCierre` | `MotivoCierreAdmin` | SoftDeleteMixin, fieldset con descripción, filtro Estado |
| `AgenciaCorresponsal` | `AgenciaCorresponsalAdmin` | SoftDeleteMixin, fieldset con descripción, filtro Estado |
| `AreaAdministrativa` | `AreaAdministrativaAdmin` | SoftDeleteMixin, fieldset con descripción, filtro Estado |
| `Ticket_estado` | `TicketEstadoAdmin` | Solo lectura de valores del sistema, fieldset explicativo |
| `Ticket_prioridad` | `TicketPrioridadAdmin` | Solo lectura de valores del sistema, fieldset explicativo |
| `Tickets` | `TicketsAdmin` | SoftDeleteMixin, fieldsets agrupados, date_hierarchy |
| `Ticket_comentarios` | `TicketComentariosAdmin` | Resumen de comentario, date_hierarchy, readonly |
| `Usuario` | `UsuarioAdmin` | Indicador visual activo/inactivo, fieldsets agrupados |

### Componentes reutilizables del Admin

**SoftDeleteMixin** — Se aplica a todos los modelos con soft-delete:

```python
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
```

El usuario ve en la lista **● Activo** (verde) o **● Inactivo** (rojo) — sin necesidad de interpretar True/False.

**Admin Actions** con feedback claro:

```python
def activar_registros(modeladmin, request, queryset):
    contador = queryset.update(activo=True)
    modeladmin.message_user(request, f'{contador} registro(s) activado(s) correctamente.')

def desactivar_registros(modeladmin, request, queryset):
    contador = queryset.update(activo=False)
    modeladmin.message_user(request, f'{contador} registro(s) desactivado(s) correctamente.')
```

Al activar/desactivar desde el dropdown de acciones, aparece un mensaje tipo: *"3 registro(s) activado(s) correctamente."*

**Filtro personalizado** — Mismo filtro reutilizable para todos los modelos:

```python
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
```

### Fieldsets con descripciones (parametrizable y entendible)

Cada formulario de edición tiene secciones agrupadas con descripciones en español:

```python
# Ejemplo: TipoSoporteAdmin
fieldsets = (
    (None, {
        'fields': ('nombre', 'activo'),
        'description': 'Define los tipos de soporte que aparecerán en los formularios de creación de tickets.'
    }),
)

# Ejemplo: TicketsAdmin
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
    ('Estado del Registro', {
        'fields': ('activo',),
        'description': 'Desactivar un ticket lo oculta de los dashboards sin borrarlo.'
    }),
)
```

### Usuarios (Soft Delete)

Admin Actions con feedback e indicador visual:

```python
def activar_usuarios(modeladmin, request, queryset):
    contador = queryset.update(is_active=True)
    modeladmin.message_user(request, f'{contador} usuario(s) activado(s) correctamente.')

def desactivar_usuarios(modeladmin, request, queryset):
    contador = queryset.update(is_active=False)
    modeladmin.message_user(request, f'{contador} usuario(s) desactivado(s) correctamente.')
```

Indicador visual en la lista de usuarios:

```python
def colorear_activo(self, obj):
    if obj.is_active:
        return format_html('<span style="color: #28a745; font-weight: bold;">● Activo</span>')
    return format_html('<span style="color: #dc3545; font-weight: bold;">● Inactivo</span>')
```

### Optimizaciones visuales en Admin

- `list_display` → columnas relevantes + `colorear_activo()` como badge ● verde/rojo
- `list_filter` → `EstadoActivoFilter` ("Solo Activos" / "Solo Inactivos") + filtros existentes
- `search_fields` → campos de texto relevantes para búsqueda rápida
- `list_per_page = 20` (catálogos) o `25` (tickets/comentarios)
- `date_hierarchy` → navegación por fechas en Tickets y Comentarios
- `readonly_fields` → campos de solo lectura como fechas de creación
- `fieldsets` → formularios agrupados en secciones con descripciones en español
- Mensajes de feedback → cada acción muestra el resultado: *"5 registro(s) desactivado(s)"*

---

## 3. Soft Delete en Modelos (Base de Datos)

### Managers

```python
class ActivosManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(activo=True)

class TodosManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()
```

### Modelos con `activo`

| Modelo | Manager por defecto | Manager alterno |
|--------|--------------------|-----------------|
| `TipoSoporte` | `ActivosManager` (solo activos) | `todos` (todos) |
| `MotivoCierre` | `ActivosManager` (solo activos) | `todos` (todos) |
| `Tickets` | `TicketsManager` (sin filtro) | — |

### Excluidos de Soft Delete

| Modelo | Motivo |
|--------|--------|
| `Ticket_estado` | Valores críticos (abierto, en_progreso, cerrado) |
| `Ticket_prioridad` | Solo 3 valores (alta, media, baja) |
| `Ticket_comentarios` | Audit trail permanente |
| `Usuario` | Ya tiene `is_active` de AbstractUser |

---

## Hoja de Ruta Paso a Paso

<execution_plan>

### Paso 1: Modelos + Managers
**Archivo:** `apps/tickets/models.py`
- Crear `ActivosManager` y `TodosManager`
- Agregar `activo = BooleanField(default=True)` a `TipoSoporte`, `MotivoCierre`, `Tickets`
- Asignar managers: `objects = ActivosManager()`, `todos = TodosManager()`
- Actualizar `get_areas_para_reporte()` y `get_opciones_soporte()` para usar nuevos managers

### Paso 2: Vistas actualizadas
**Archivo:** `apps/usuario/views.py`
- Cambiar 3 querysets de reportes a `.todos.` (líneas ~589, ~602, ~616)
- Esto permite que reportes vean motivos/tipos inactivos que ya estaban en uso

### Paso 3: Admin de Django (Catálogos)
**Archivo:** `apps/tickets/admin.py`
- Crear `SoftDeleteMixin` con `colorear_activo()` (badge ● verde/rojo) + actions
- Crear `EstadoActivoFilter` reutilizable para todos los modelos
- Registrar y configurar `TipoSoporteAdmin`, `MotivoCierreAdmin`, `AgenciaCorresponsalAdmin`, `AreaAdministrativaAdmin`
  - `list_display` con `colorear_activo`
  - `list_filter` con `EstadoActivoFilter`
  - `fieldsets` con descripciones en español
- Configurar `TicketsAdmin` con 5 secciones agrupadas, `date_hierarchy`, `readonly_fields`
- Configurar `TicketComentariosAdmin` con resumen de comentario y `date_hierarchy`
- Mantener `TicketEstadoAdmin` y `TicketPrioridadAdmin` como solo edición (sin soft-delete)

### Paso 4: Admin de Django (Usuarios)
**Archivo:** `apps/usuario/admin.py`
- Agregar `EstadoUsuarioFilter` para filtrar por activos/inactivos
- Agregar `colorear_activo()` con badge ● verde/rojo
- Agregar Admin Actions: `activar_usuarios`, `desactivar_usuarios` con mensajes de feedback
- Reorganizar `fieldsets` en secciones: Información Personal / Roles y Acceso / Permisos / Fechas

### Paso 5: Migraciones
```bash
python manage.py makemigrations tickets
python manage.py migrate tickets
```

### Paso 6: UI/UX - Base del Dashboard
**Archivos:** `templates/base.html`, `static/css/dashboard.css`
- Crear layout base con sidebar responsivo + header + content
- Definir variables CSS (colores, sombras, radios)
- Estructura base que heredarán todos los templates

### Paso 7: UI/UX - Refactorizar templates individuales
**Archivos:** (7 templates)
- `templates/admin/admin.html` — Dashboard admin con cards métricas + tabla
- `templates/superadmin/superadmin_dashboard.html` — Dashboard superadmin
- `templates/index.html` — Dashboard colaborador
- `templates/tickets.html` — Tickets cerrados
- `templates/ticket_detail.html` — Detalle de ticket
- `templates/admin/chat_admin.html` — Chat admin
- `templates/superadmin/superadmin_reportes.html` — Reportes

### Paso 8: Personalizar Django Admin
**Archivo:** `templates/admin/base_site.html`
- Aplicar misma identidad visual al admin de Django
- Consistencia entre dashboard y admin

### Paso 9: Pruebas y validación
- Migraciones aplicadas correctamente
- Filtros de catálogo muestran solo activos
- Soft delete desde admin funciona
- Dashboard responsivo en mobile/desktop
- Reportes del superadmin no se rompen con datos inactivos

</execution_plan>

---

## Archivos creados vs modificados

| Acción | Archivo | Estado |
|--------|---------|--------|
| **Modificar** | `apps/tickets/models.py` | ✅ Completado |
| **Modificar** | `apps/tickets/admin.py` | ✅ Completado |
| **Modificar** | `apps/usuario/admin.py` | ✅ Completado |
| **Modificar** | `apps/usuario/views.py` | ✅ Completado |
| **Migración** | `apps/tickets/migrations/0007_*.py` | ✅ Completado |
| **Crear** | `static/css/dashboard.css` | ⏳ Pendiente |
| **Modificar** | `templates/base.html` | ⏳ Pendiente |
| **Modificar** | `templates/admin/base_site.html` | ⏳ Pendiente |
| **Modificar** | `templates/admin/admin.html` | ⏳ Pendiente |
| **Modificar** | `templates/superadmin/superadmin_dashboard.html` | ⏳ Pendiente |
| **Modificar** | `templates/index.html` | ⏳ Pendiente |
| **Modificar** | `templates/tickets.html` | ⏳ Pendiente |
| **Modificar** | `templates/ticket_detail.html` | ⏳ Pendiente |
| **Modificar** | `templates/admin/chat_admin.html` | ⏳ Pendiente |
| **Modificar** | `templates/superadmin/superadmin_reportes.html` | ⏳ Pendiente |
| **Modificar** | `templates/usuario/cambiar_contrasena.html` | ⏳ Pendiente |

---

</execution_parameter>

