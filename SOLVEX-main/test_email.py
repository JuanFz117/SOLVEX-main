"""
Script de prueba para enviar correo de notificación via SendGrid.
Ejecutar: venv/bin/python test_email.py
"""
import os, sys, django

sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Mesa_de_Ayuda.settings')
django.setup()

from apps.tickets.models import Tickets, Ticket_estado, TipoSoporte, AgenciaCorresponsal, AreaAdministrativa, Ticket_prioridad
from apps.usuario.models import Usuario

DESTINO = 'aprendiz.ti@congente.coop'

# 1. Crear datos de prueba
colab, _ = Usuario.objects.get_or_create(
    username='test_email_colab', defaults={
        'id_usuario': 9001, 'rol': 'colaborador', 'email': DESTINO
    }
)
admin, _ = Usuario.objects.get_or_create(
    username='test_email_admin', defaults={
        'id_usuario': 9002, 'rol': 'admin', 'email': 'admin_test@congente.coop'
    }
)
ts, _ = TipoSoporte.objects.get_or_create(nombre='Soporte Técnico')
est, _ = Ticket_estado.objects.get_or_create(id_estado='abierto', defaults={'nombre': 'Abierto'})
ag, _ = AgenciaCorresponsal.objects.get_or_create(nombre='No Aplica')
ar, _ = AreaAdministrativa.objects.get_or_create(nombre='No Aplica')
pr, _ = Ticket_prioridad.objects.get_or_create(nombre='Media')
admin.categoria.add(ts)

ticket, _ = Tickets.objects.get_or_create(
    usuario=colab, motivo='PRUEBA - Test de notificación',
    defaults={
        'tipo_soporte': ts, 'agencia_corresponsal': ag,
        'administrativa': ar,
        'detalle': 'Este es un correo de prueba del sistema de notificaciones SOLVEX.',
        'id_estado': est, 'id_prioridad': pr,
    }
)

print(f"Ticket #{ticket.id} | Destino: {DESTINO}")

# 2. Probar NOTIFICACIÓN CREADO → se envía a los admins de la categoría
from apps.usuario.email_sengrid import enviar_correo_notificacion
print("\n--- 1) NOTIFICACIÓN CREADO (admin.email) ---")
r = enviar_correo_notificacion('creado', ticket)
print(f"   Resultado: {r}")

# 3. Probar NOTIFICACIÓN UPDATE → envía a destinatario específico
print("\n--- 2) NOTIFICACIÓN UPDATE (mensaje) ---")
r = enviar_correo_notificacion('update', ticket, {
    'destinatario_email': DESTINO,
    'admin_nombre': 'Admin SOLVEX',
    'comentario': 'Este es un mensaje de prueba desde el script de testing.',
    'es_mensaje': True,
    'es_para_admin': False,
})
print(f"   Resultado: {r}")

# 4. Probar NOTIFICACIÓN CERRADO → se envía a ticket.usuario.email
print("\n--- 3) NOTIFICACIÓN CERRADO (ticket.usuario.email) ---")
r = enviar_correo_notificacion('cerrado', ticket, {
    'admin_nombre': 'Admin SOLVEX',
    'comentario_cierre': 'Ticket resuelto satisfactoriamente.',
})
print(f"   Resultado: {r}")

print("\n✅ Prueba completada. Revisa la bandeja de entrada de aprendiz.ti@congente.coop")
