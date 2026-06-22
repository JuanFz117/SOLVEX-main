# Plan de Refactorización: Campo `activo` en Modelos

## Objetivo

Agregar un campo booleano `activo` (1/0) a los modelos seleccionados para permitir desactivar registros sin eliminarlos físicamente, mejorando el control de datos y la trazabilidad.

## Alcance

| Modelo | Acción | Manager |
|--------|--------|---------|
| `TipoSoporte` | Agregar `activo` | `ActivosManager` (filtra inactivos por defecto) |
| `MotivoCierre` | Agregar `activo` | `ActivosManager` (filtra inactivos por defecto) |
| `Tickets` | Agregar `activo` | Sin manager especial (filtrado explícito) |

### Excluidos

| Modelo | Motivo |
|--------|--------|
| `Ticket_estado` | Crítico para el funcionamiento del sistema |
| `Ticket_prioridad` | Crítico para el funcionamiento del sistema |
| `Ticket_comentarios` | Audit trail, no requiere soft-delete |
| `Usuario` | Ya tiene `is_active` de `AbstractUser` |

---

## Paso 1: Managers base

**Archivo:** `apps/tickets/models.py`

Agregar antes de cualquier modelo:

```python
class ActivosManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(activo=True)


class TodosManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()
```

---

## Paso 2: Campo `activo` en modelos

### TipoSoporte

```python
class TipoSoporte(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    activo = models.BooleanField(default=True)

    objects = ActivosManager()
    todos = TodosManager()
```

### MotivoCierre

```python
class MotivoCierre(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    activo = models.BooleanField(default=True)

    objects = ActivosManager()
    todos = TodosManager()
```

### Tickets

```python
class Tickets(models.Model):
    # ... campos existentes ...
    activo = models.BooleanField(default=True)

    objects = TicketsManager()
```

---

## Paso 3: Querysets en models.py

### `get_areas_para_reporte` (~línea 256)

Cambiar filtros explícitos de `activo=True` — ya no son necesarios:

```python
# ANTES
AgenciaCorresponsal.objects.filter(activo=True)

# DESPUÉS (el manager ya filtra)
AgenciaCorresponsal.objects.all()
```

### `get_opciones_soporte` (~línea 271)

```python
# ANTES
'Tipo_de_Soporte': TipoSoporte.objects.all(),

# DESPUÉS (igual, el manager ya filtra solo activos)
'Tipo_de_Soporte': TipoSoporte.objects.all(),
```

---

## Paso 4: Querysets en vistas

### `apps/usuario/views.py`

| Línea | Uso | Cambio |
|-------|-----|--------|
| ~589 | `MotivoCierre.objects.filter(id=motivo_cierre_filtro).first()` | → `MotivoCierre.todos.filter(id=motivo_cierre_filtro).first()` |
| ~602 | `MotivoCierre.objects.values_list('id', 'nombre')` | → `MotivoCierre.todos.values_list('id', 'nombre')` |
| ~616 | `TipoSoporte.objects.filter(id=categoria_filtro).first()` | → `TipoSoporte.todos.filter(id=categoria_filtro).first()` |

Estos cambian a `todos` porque en reportes se necesita acceder a motivos/tipos que ya estén desactivados pero que fueron usados en tickets existentes.

---

## Paso 5: Admin de Django

### `apps/tickets/admin.py`

Registrar modelos que faltan y agregar columna `activo`:

```python
from .models import (
    Tickets, Ticket_comentarios, Ticket_estado,
    Ticket_prioridad, TipoSoporte, MotivoCierre,
    AgenciaCorresponsal, AreaAdministrativa
)


@admin.register(TipoSoporte)
class TipoSoporteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre',)


@admin.register(MotivoCierre)
class MotivoCierreAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'nombre', 'activo')
    list_filter = ('activo',)
    search_fields = ('codigo', 'nombre')


@admin.register(Tickets)
class TicketsAdmin(admin.ModelAdmin):
    list_display = ('id', 'motivo', 'usuario', 'id_estado', 'activo')
    list_filter = ('activo', 'id_estado')
```

---

## Paso 6: Migraciones

```bash
python manage.py makemigrations tickets
python manage.py migrate tickets
```

Todos los registros existentes recibirán `activo=True` por defecto.

---

## Resumen de cambios por archivo

| Archivo | Tipo de cambio |
|---------|---------------|
| `apps/tickets/models.py` | +2 managers, +3 campos, +2 asignaciones de manager |
| `apps/tickets/views.py` | Sin cambios (uso de MotivoCierre/TipoSoporte ya filtran con el manager) |
| `apps/usuario/views.py` | 3 líneas cambian a `.todos.` para reportes |
| `apps/tickets/admin.py` | +3 clases Admin registradas, +columna `activo` en list_display |
| `apps/tickets/forms.py` | Sin cambios (ModelChoiceField usa `objects.all()` automáticamente) |

---

## Riesgos y mitigaciones

| Riesgo | Mitigación |
|--------|-----------|
| Desactivar un tipo soporte usado en tickets | El FK con `PROTECT` evita borrado; tickets existentes mantienen la relación |
| Reportes no muestran motivos desactivados | Se usa `.todos.` en reportes (no el manager por defecto) |
| Tickets nuevos no muestran catálogos | El `ActivosManager` solo oculta inactivos; los activos se siguen mostrando |
