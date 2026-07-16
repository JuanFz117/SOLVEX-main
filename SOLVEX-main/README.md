# SOLVEX - Sistema de Gestión de Tickets

Sistema helpdesk para la gestión de solicitudes de soporte técnico con roles diferenciados, chat en tiempo real, notificaciones por correo electrónico y generación de reportes.

## Tecnologías

| Componente | Tecnología |
|---|---|
| Backend | Django 5.1.7 + Daphne (ASGI) |
| WebSockets | Django Channels + Redis |
| Base de datos | MySQL 8 (producción) / SQLite (desarrollo) |
| Correos | SendGrid (4 plantillas dinámicas) |
| PDF | WeasyPrint |
| Gráficos | matplotlib |
| Contenedores | Docker + Docker Compose |

## Arquitectura

```
                    ┌──────────────┐
                    │   Daphne     │ (ASGI: HTTP + WebSocket)
                    └──────┬───────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        ┌──────────┐ ┌──────────┐ ┌──────────┐
        │ Django   │ │ Channels │ │ SendGrid │
        │ Views    │ │ Consumers│ │ API      │
        └────┬─────┘ └────┬─────┘ └──────────┘
             │            │
        ┌────▼─────┐ ┌───▼──────┐
        │  MySQL   │ │  Redis   │
        └──────────┘ └──────────┘
```

**Servicios Docker:**
- `db` — MySQL 8.0.32 (puerto 3308)
- `redis` — Redis 7 (puerto 6379)
- `web` — Django + Daphne (puerto 8000)
- `worker` — Cron para recordatorios

## Roles

| Rol | Acceso |
|---|---|
| **Superadmin** | Todos los tickets, todas las categorías, reportes globales |
| **Admin** | Tickets de su(s) categoría(s), los toma/asigna/cierra |
| **Colaborador** | Crea y consulta sus propios tickets |

## Instalación

### Docker (producción)

```bash
# Construir y levantar
docker-compose up -d --build

# Migraciones
docker-compose exec web python manage.py migrate

# Cargar datos maestros
docker-compose exec web mysql -h db -u solvex -p solvex < solvex_datos_maestros.sql

# Crear superusuario
docker-compose exec web python manage.py createsuperuser

# Importar usuarios (opcional)
docker-compose exec web python manage.py import_users users.csv
```

### Manual (desarrollo)

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configurar .env (ver sección configuración)
python manage.py migrate
python manage.py runserver

# WebSocket (producción local)
daphne Mesa_de_Ayuda.asgi:application
```

## Configuración

### `.env`

```env
SECRET_KEY=your-django-secret-key
DEBUG=True

DB_NAME=solvex
DB_USER=solvex
DB_PASSWORD=your-db-password
DB_HOST=db
DB_PORT=3306

SENDGRID_API_KEY=SG.your-api-key
```

### SendGrid

El sistema usa 4 plantillas dinámicas de SendGrid:

| Plantilla | ID | Propósito |
|---|---|---|
| Ticket Creado | `SENDGRID_CREATED_TEMPLATE_ID` | Notifica a admins cuando se crea un ticket |
| Ticket Cerrado | `SENDGRID_CLOSED_TEMPLATE_ID` | Notifica al creador cuando se cierra |
| Actualización | `SENDGRID_UPDATE_TEMPLATE_ID` | Tomado, reasignado o nuevo comentario |
| Recordatorio | `SENDGRID_REMINDER_TEMPLATE_ID` | Inactividad > 8h |

Las variables Handlebars enviadas a cada plantilla están documentadas en `apps/usuario/email_sengrid.py`.

**Remitente verificado:** `actualizaciones@congente.co`

## URLs

### Tickets (`/tickets/`)

| Ruta | Vista | Método |
|---|---|---|
| `/inicio/` | Creación de ticket (colaborador) | GET, POST |
| `/resueltos/` | Tickets cerrados del colaborador | GET |
| `/detalle/ticket-<id>/` | Detalle de ticket (colaborador) | GET |
| `/admin/ticket-<ticket_id>/` | Chat admin del ticket | GET, POST |

### Usuario (`/usuario/`)

| Ruta | Vista | Método |
|---|---|---|
| `/dashboard/` | Dashboard colaborador | GET |
| `/admin_dashboard/` | Dashboard admin | GET |
| `/mis_tickets/` | Tickets asignados al admin | GET |
| `/superadmin_dashboard/` | Dashboard superadmin | GET |
| `/reporte_superadmin/` | Reportes con gráficos y PDF | GET |
| `/cambiar_contrasena/` | Cambio de contraseña | GET, POST |
| `/password_change_check/` | Redirección post-login | GET |
| `/ticket/<id>/tomar/` | Tomar ticket | POST |
| `/ticket/<id>/reasignar/` | Reasignar ticket | POST |
| `/ticket/<id>/cerrar/` | Cerrar ticket con motivo | POST |
| `/resueltos_admin/` | Tickets cerrados (admin) | GET |

### WebSockets

| Ruta | Consumer | Propósito |
|---|---|---|
| `ws/ticket/<id>/chat/` | `TicketChatConsumer` | Chat en tiempo real por ticket |
| `ws/admin_dashboard/` | `AdminDashboardConsumer` | Notificaciones de nuevos tickets |

## Modelo de Datos

### Tickets

```
Tickets
├── usuario (FK → Usuario)           — Creador del ticket
├── asignado_a (FK → Usuario)        — Admin que lo tomó
├── tipo_soporte (FK → TipoSoporte)  — Categoría
├── id_estado (FK → Ticket_estado)   — abierto / en_progreso / cerrado
├── id_prioridad (FK → Ticket_prioridad) — alta / media / baja
├── agencia_corresponsal (FK)
├── administrativa (FK)
├── motivo_cierre (FK → MotivoCierre)
├── fecha_creacion / fecha_asignacion / fecha_cierre
├── motivo / detalle / adjuntos
└── Comentarios (Ticket_comentarios)
    ├── autor (FK → Usuario)
    └── detalle_comentario / adjunto / hora_comentario
```

### Usuario

```
Usuario (AbstractUser)
├── id_usuario (Integer, unique) — Cédula
├── nombre / cargo / area_agencia
├── email (unique)
├── rol (superadmin / admin / colaborador)
├── categoria (M2M → TipoSoporte) — Categorías que puede atender
└── debe_cambiar_contrasena (Boolean)
```

## Notificaciones por Correo

El flujo de notificaciones se define en `apps/usuario/email_sengrid.py`:

1. **Ticket creado** → Correo a todos los admins cuya `categoria` M2M contenga el `tipo_soporte` del ticket
2. **Admin toma ticket** → Correo al colaborador creador (`es_tomado=True`)
3. **Admin comenta** → Correo al colaborador (`es_mensaje=True`)
4. **Reasignación** → Correo a admins de la nueva categoría (`es_reasignacion=True`)
5. **Ticket cerrado** → Correo al colaborador creador
6. **Recordatorio inactividad** → Vía cron (7:00 y 16:00), si >8h sin actividad

## Desarrollo

### Migraciones

```bash
python manage.py makemigrations usuario
python manage.py makemigrations tickets
python manage.py migrate
```

### Pruebas de correo

```bash
python test_email.py              # Prueba individual (creado, update, cerrado)
python test_ciclo_completo.py     # Flujo completo E2E
python manage.py enviar_recordatorios_test  # Recordatorio inactividad
```

### Tests unitarios

```bash
python manage.py test apps.tickets
```

## Despliegue

```bash
# Build e inicio
docker-compose up -d --build

# Ver logs
docker-compose logs -f web

# Bash dentro del contenedor
docker-compose exec web bash

# Limpiar todo (volúmenes + imágenes)
docker-compose down --volumes --rmi all
```

## Estructura del Proyecto

```
Mesa_de_Ayuda/
├── Mesa_de_Ayuda/           # Configuración Django
│   ├── settings.py          # Settings principales
│   ├── urls.py              # URLs raíz
│   └── asgi.py              # Configuración ASGI + Channels
├── apps/
│   ├── tickets/             # App de tickets
│   │   ├── models.py        # Tickets, TipoSoporte, catálogos
│   │   ├── views.py         # Vistas de tickets
│   │   ├── consumers.py     # WebSocket consumers
│   │   ├── forms.py         # Formularios
│   │   └── urls.py          # URLs de tickets
│   └── usuario/             # App de usuarios
│       ├── models.py        # Usuario personalizado
│       ├── views.py         # Dashboards, tomar/cerrar/reasignar
│       ├── email_sengrid.py # Notificaciones SendGrid
│       ├── forms.py         # Login, cambio contraseña
│       ├── urls.py          # URLs de usuario
│       └── management/      # Comandos personalizados
│           └── commands/
│               ├── import_users.py
│               ├── send_daily_emails.py
│               └── enviar_recordatorios_test.py
├── templates/               # Plantillas Django
│   ├── base.html
│   ├── index.html
│   ├── ticket_detail.html
│   ├── tickets.html
│   ├── admin/               # Vistas admin
│   ├── usuario/             # Dashboards colaborador
│   ├── superadmin/          # Dashboards superadmin
│   └── registration/        # Login
├── static/                  # Archivos estáticos
│   ├── css/
│   ├── js/
│   └── images/
├── adjuntos/                # Archivos subidos
├── staticfiles/             # collectstatic
├── docker-compose.yml
├── Dockerfile
├── Dockerfile.worker
├── requirements.txt
├── solvex_datos_maestros.sql
├── users.csv
├── cron_entrypoint.sh
├── my_cron_jobs
├── test_email.py
└── test_ciclo_completo.py
```
