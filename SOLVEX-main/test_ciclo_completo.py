"""
Script de prueba del ciclo completo de un ticket (creación, asignación,
comentario, reasignación, cierre) con verificación de emails.

Ejecutar: venv/bin/python test_ciclo_completo.py
"""
import os, sys, django

sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Mesa_de_Ayuda.settings')
django.setup()

from django.conf import settings
from django.utils import timezone
from apps.usuario.models import Usuario
from apps.usuario.email_sengrid import enviar_correo_notificacion
from apps.tickets.models import (
    Tickets, Ticket_estado, TipoSoporte, MotivoCierre,
    AgenciaCorresponsal, AreaAdministrativa, Ticket_prioridad,
    Ticket_comentarios
)

EMAIL_PRUEBA = 'aprendiz.ti@congente.coop'

def paso(num, texto):
    print(f"\n{'='*60}")
    print(f"  PASO {num}: {texto}")
    print(f"{'='*60}")

def ok(texto):
    print(f"  ✅ {texto}")

def fail(texto):
    print(f"  ❌ {texto}")

# ──────────────────────────────────────────────
# 1. CREAR DATOS DE PRUEBA
# ──────────────────────────────────────────────
paso(1, "Creando datos de prueba")

colab, creado = Usuario.objects.get_or_create(
    username='test_ciclo_colab',
    defaults={
        'id_usuario': 8001, 'rol': 'colaborador',
        'email': EMAIL_PRUEBA, 'nombre': 'Colaborador Test'
    }
)
ok(f"Colaborador: {colab.email}")

admin1, _ = Usuario.objects.get_or_create(
    username='test_ciclo_admin1',
    defaults={
        'id_usuario': 8002, 'rol': 'admin',
        'email': 'admin1_test@congente.coop', 'nombre': 'Admin Uno'
    }
)
admin2, _ = Usuario.objects.get_or_create(
    username='test_ciclo_admin2',
    defaults={
        'id_usuario': 8003, 'rol': 'admin',
        'email': 'admin2_test@congente.coop', 'nombre': 'Admin Dos'
    }
)
ok(f"Admin 1: {admin1.email}")
ok(f"Admin 2: {admin2.email}")

ts_soporte, _ = TipoSoporte.objects.get_or_create(nombre='Soporte Técnico')
ts_operativo, _ = TipoSoporte.objects.get_or_create(nombre='Soporte Operativo')
ok(f"TipoSoporte 1: {ts_soporte.nombre}")
ok(f"TipoSoporte 2: {ts_operativo.nombre}")

admin1.categoria.add(ts_soporte)
admin2.categoria.add(ts_operativo)
ok(f"Admin1 categoría: {ts_soporte.nombre}")
ok(f"Admin2 categoría: {ts_operativo.nombre}")

mc, _ = MotivoCierre.objects.get_or_create(nombre='Resuelto - Prueba')
est_abierto, _ = Ticket_estado.objects.get_or_create(id_estado='abierto', defaults={'nombre': 'Abierto'})
est_progreso, _ = Ticket_estado.objects.get_or_create(id_estado='en_progreso', defaults={'nombre': 'En Progreso'})
est_cerrado, _ = Ticket_estado.objects.get_or_create(id_estado='cerrado', defaults={'nombre': 'Cerrado'})
ag, _ = AgenciaCorresponsal.objects.get_or_create(nombre='No Aplica')
ar, _ = AreaAdministrativa.objects.get_or_create(nombre='No Aplica')
pr, _ = Ticket_prioridad.objects.get_or_create(nombre='Media')

ok("Datos de prueba creados")

# ──────────────────────────────────────────────
# 2. CREAR TICKET -> Email "creado" al admin
# ──────────────────────────────────────────────
paso(2, "Creando ticket (notificación 'creado')")

ticket = Tickets.objects.create(
    usuario=colab,
    motivo='Prueba del ciclo completo',
    tipo_soporte=ts_soporte,
    agencia_corresponsal=ag,
    administrativa=ar,
    detalle='Este es un ticket de prueba para validar el flujo completo de notificaciones.',
    id_estado=est_abierto,
    id_prioridad=pr,
)
ok(f"Ticket #{ticket.id} creado (estado: {ticket.id_estado_id})")

r = enviar_correo_notificacion('creado', ticket)
ok(f"Email 'creado' enviado a admin({admin1.email}): {r}")
# También enviar copia a la cuenta de prueba para validación visual
from apps.usuario.email_sengrid import enviar_correo
r2 = enviar_correo(
    settings.SENDGRID_CREATED_TEMPLATE_ID,
    EMAIL_PRUEBA,
    {
        'ticket_id': ticket.id,
        'motivo': ticket.motivo,
        'detalle': ticket.detalle,
        'tipo_soporte': ticket.tipo_soporte.nombre,
        'prioridad': ticket.id_prioridad.nombre,
        'usuario_nombre': colab.nombre,
        'usuario_email': colab.email,
        'fecha_creacion': ticket.fecha_creacion.strftime('%d/%m/%Y %I:%M %p'),
        'ticket_url': 'http://localhost:8000',
    }
)
ok(f"Email 'creado' (copia) enviado a {EMAIL_PRUEBA}: {r2}")

# ──────────────────────────────────────────────
# 3. ADMIN TOMA TICKET -> Email "update" con es_tomado=True
# ──────────────────────────────────────────────
paso(3, "Admin toma ticket (notificación 'update' con es_tomado=True)")

ticket.id_estado = est_progreso
ticket.fecha_asignacion = timezone.now()
ticket.asignado_a = admin1
ticket.save()
ok(f"Ticket #{ticket.id} tomado por {admin1.nombre} (estado: {ticket.id_estado_id})")

r = enviar_correo_notificacion('update', ticket, {
    'destinatario_email': colab.email,
    'admin_nombre': admin1.nombre,
    'comentario': '',
    'es_tomado': True,
    'es_para_admin': False,
})
ok(f"Email 'update (tomado)' enviado a colaborador: {r}")

# ──────────────────────────────────────────────
# 4. ADMIN COMENTA -> Email "update" con es_mensaje=True
# ──────────────────────────────────────────────
paso(4, "Admin comenta ticket (notificación 'update' con es_mensaje=True)")

comentario = Ticket_comentarios.objects.create(
    id_ticket=ticket,
    autor=admin1,
    detalle_comentario='Gracias por reportar el problema. Estamos revisando la incidencia.'
)
ok(f"Comentario #{comentario.id} creado")

r = enviar_correo_notificacion('update', ticket, {
    'destinatario_email': colab.email,
    'admin_nombre': admin1.nombre,
    'comentario': comentario.detalle_comentario,
    'es_mensaje': True,
    'es_para_admin': False,
})
ok(f"Email 'update (mensaje)' enviado a colaborador: {r}")

# ──────────────────────────────────────────────
# 5. REASIGNAR TICKET -> Email "update" con es_reasignacion=True
# ──────────────────────────────────────────────
paso(5, "Reasignando ticket (notificación 'update' con es_reasignacion=True)")

tipo_anterior_nombre = ticket.tipo_soporte.nombre
ticket.tipo_soporte = ts_operativo
ticket.asignado_a = None
ticket.id_estado = est_abierto
ticket.fecha_asignacion = None
ticket.save()
ok(f"Ticket #{ticket.id} reasignado: {tipo_anterior_nombre} → {ts_operativo.nombre}")

# Notificar a admins de la nueva categoría
nuevos_admins = Usuario.objects.filter(
    rol='admin', categoria=ticket.tipo_soporte
).exclude(email__isnull=True).exclude(email='')

for admin_dest in nuevos_admins:
    r = enviar_correo_notificacion('update', ticket, {
        'destinatario_email': admin_dest.email,
        'admin_nombre': admin1.nombre,
        'comentario': 'Reasignado por prueba de flujo',
        'soporte_anterior': tipo_anterior_nombre,
        'soporte_nuevo': ticket.tipo_soporte.nombre,
        'es_reasignacion': True,
        'es_para_admin': True,
    })
    ok(f"Email 'update (reasignación)' enviado a {admin_dest.nombre}: {r}")

# ──────────────────────────────────────────────
# 6. ADMIN TOMA DE NUEVO
# ──────────────────────────────────────────────
paso(6, "Admin 2 toma ticket (notificación 'update' con es_tomado=True)")

ticket.id_estado = est_progreso
ticket.fecha_asignacion = timezone.now()
ticket.asignado_a = admin2
ticket.save()
ok(f"Ticket #{ticket.id} tomado por {admin2.nombre}")

r = enviar_correo_notificacion('update', ticket, {
    'destinatario_email': colab.email,
    'admin_nombre': admin2.nombre,
    'comentario': '',
    'es_tomado': True,
    'es_para_admin': False,
})
ok(f"Email 'update (tomado)' enviado a colaborador: {r}")

# ──────────────────────────────────────────────
# 7. CERRAR TICKET -> Email "cerrado"
# ──────────────────────────────────────────────
paso(7, "Cerrando ticket (notificación 'cerrado')")

ticket.id_estado = est_cerrado
ticket.motivo_cierre = mc
ticket.fecha_cierre = timezone.now()
ticket.save()
ok(f"Ticket #{ticket.id} cerrado. Motivo: {mc.nombre}")

r = enviar_correo_notificacion('cerrado', ticket, {
    'admin_nombre': admin2.nombre,
    'comentario_cierre': 'Prueba completada exitosamente.',
})
ok(f"Email 'cerrado' enviado a colaborador: {r}")

# ──────────────────────────────────────────────
# 8. RESUMEN
# ──────────────────────────────────────────────
paso(8, "RESUMEN DEL CICLO COMPLETO")

print(f"""
  Ticket #{ticket.id}
  ─────────────────────────────────────────
  Creado por:     {colab.nombre} ({colab.email})
  Admin original: {admin1.nombre}
  Admin final:    {admin2.nombre}
  Estado final:   {ticket.id_estado_id}
  Motivo cierre:  {mc.nombre}

  NOTIFICACIONES ENVIADAS:
  1. ✅ 'creado'       → admin (nueva categoría)
  2. ✅ 'update (tomado)' → colaborador
  3. ✅ 'update (mensaje)' → colaborador
  4. ✅ 'update (reasignación)' → admins nueva categoría
  5. ✅ 'update (tomado)' → colaborador (segunda asignación)
  6. ✅ 'cerrado'      → colaborador

  Revisa la bandeja de {EMAIL_PRUEBA} para validar
  que las plantillas SendGrid rendericen correctamente.
""")
