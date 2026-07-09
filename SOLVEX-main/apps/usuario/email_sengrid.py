import logging
from datetime import timedelta
from django.utils import timezone
from django.conf import settings
from sendgrid import SendGridAPIClient # type: ignore
from sendgrid.helpers.mail import Mail # type: ignore
from apps.tickets.models import Tickets, Ticket_comentarios
from apps.usuario.models import Usuario
from django.urls import reverse

logger = logging.getLogger(__name__)

TIPOS_NOTIFICACION = {
    'creado': {
        'template_id': settings.SENDGRID_CREATED_TEMPLATE_ID,
        'subject': 'Nuevo Ticket',
    },
    'cerrado': {
        'template_id': settings.SENDGRID_CLOSED_TEMPLATE_ID,
        'subject': 'Ticket Cerrado',
    },
    'update': {
        'template_id': settings.SENDGRID_UPDATE_TEMPLATE_ID,
        'subject': 'Actualización de Ticket',
    },
}

TEMPLATE_ID_MAP = {
    'creado': settings.SENDGRID_CREATED_TEMPLATE_ID,
    'cerrado': settings.SENDGRID_CLOSED_TEMPLATE_ID,
    'update': settings.SENDGRID_UPDATE_TEMPLATE_ID,
}


def _build_ticket_url(ticket, es_para_admin=False):
    try:
        if es_para_admin:
            return settings.SITE_URL + reverse('tickets:admin_ticket_detail', kwargs={'ticket_id': ticket.id})
        return settings.SITE_URL + reverse('tickets:ticket_detalle', kwargs={'id': ticket.id})
    except Exception:
        return settings.SITE_URL


def enviar_correo(template_id, destinatario_email, dynamic_data):
    if not settings.SENDGRID_API_KEY:
        logger.error("SENDGRID_API_KEY no configurada")
        return False
    if not template_id:
        logger.error("template_id no configurado")
        return False
    try:
        mensaje = Mail(
            from_email=settings.SENDGRID_FROM_EMAIL,
            to_emails=destinatario_email,
        )
        mensaje.template_id = template_id
        mensaje.dynamic_template_data = dynamic_data
        sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sg.send(mensaje)
        logger.info(f"Correo enviado a {destinatario_email}. Status: {response.status_code}")
        return True
    except Exception as e:
        logger.error(f"Error enviando correo a {destinatario_email}: {e}", exc_info=True)
        return False


def enviar_correo_notificacion(tipo, ticket, datos_extra=None):
    """
    Envía un correo de notificación según el tipo de evento.
    
    Args:
        tipo: 'creado', 'cerrado', 'update'
        ticket: instancia de Tickets
        datos_extra: dict con datos específicos del evento
    """
    template_id = TEMPLATE_ID_MAP.get(tipo)
    if not template_id:
        logger.error(f"Tipo de notificación desconocido: {tipo}")
        return False

    if tipo == 'creado':
        return _enviar_creado(template_id, ticket, datos_extra)
    elif tipo == 'cerrado':
        return _enviar_cerrado(template_id, ticket, datos_extra)
    elif tipo == 'update':
        return _enviar_update(template_id, ticket, datos_extra)
    return False


def _enviar_creado(template_id, ticket, extra):
    # Enviar a todos los admins de la categoría del ticket
    admins = Usuario.objects.filter(
        rol='admin',
        categoria=ticket.tipo_soporte
    ).exclude(email__isnull=True).exclude(email='')

    if not admins.exists():
        logger.warning(f"Ticket {ticket.id}: No hay admins con email para la categoría {ticket.tipo_soporte}")
        return False

    success = True
    for admin in admins:
        data = {
            'ticket_id': ticket.id,
            'motivo': ticket.motivo,
            'detalle': ticket.detalle,
            'tipo_soporte': ticket.tipo_soporte.nombre if ticket.tipo_soporte else '',
            'prioridad': ticket.id_prioridad.nombre if ticket.id_prioridad else 'No asignada',
            'usuario_nombre': ticket.usuario.nombre if ticket.usuario else '',
            'usuario_email': ticket.usuario.email if ticket.usuario else '',
            'fecha_creacion': ticket.fecha_creacion.strftime('%d/%m/%Y %I:%M %p') if ticket.fecha_creacion else '',
            'ticket_url': _build_ticket_url(ticket, es_para_admin=True),
        }
        if not enviar_correo(template_id, admin.email, data):
            success = False
    return success


def _enviar_cerrado(template_id, ticket, extra):
    if not ticket.usuario or not ticket.usuario.email:
        logger.warning(f"Ticket {ticket.id}: El creador no tiene email")
        return False

    data = {
        'ticket_id': ticket.id,
        'motivo': ticket.motivo,
        'admin_nombre': extra.get('admin_nombre', '') if extra else '',
        'motivo_cierre': ticket.motivo_cierre.nombre if ticket.motivo_cierre else '',
        'comentario_cierre': extra.get('comentario_cierre', '') if extra else '',
        'fecha_cierre': ticket.fecha_cierre.strftime('%d/%m/%Y %I:%M %p') if ticket.fecha_cierre else '',
        'ticket_url': _build_ticket_url(ticket, es_para_admin=False),
    }
    return enviar_correo(template_id, ticket.usuario.email, data)


def _enviar_update(template_id, ticket, extra):
    if not extra:
        return False

    destinatario_email = extra.get('destinatario_email')
    if not destinatario_email:
        logger.warning(f"Ticket {ticket.id}: No hay destinatario para notificación update")
        return False

    data = {
        'ticket_id': ticket.id,
        'motivo': ticket.motivo,
        'detalle': ticket.detalle,
        'admin_nombre': extra.get('admin_nombre', ''),
        'comentario': extra.get('comentario', ''),
        'soporte_anterior': extra.get('soporte_anterior', ''),
        'soporte_nuevo': extra.get('soporte_nuevo', ''),
        'fecha_actualizacion': timezone.now().strftime('%d/%m/%Y %I:%M %p'),
        'ticket_url': _build_ticket_url(ticket, es_para_admin=extra.get('es_para_admin', False)),
        'es_tomado': bool(extra.get('es_tomado', False)),
        'es_reasignacion': bool(extra.get('es_reasignacion', False)),
        'es_mensaje': bool(extra.get('es_mensaje', False)),
    }
    return enviar_correo(template_id, destinatario_email, data)


def enviar_correo_recordatorio(destinatario_email, destinatario_nombre, ticket, ultimo_mensaje_relevante, es_para_admin=False,tiempo_inactivo="8 horas"):
    """
    Construye y envía un correo de recordatorio usando SendGrid.
    """
    if not settings.SENDGRID_API_KEY:
        logger.error("SENDGRID_API_KEY no configurada en settings.py")
        return False
    
    if not settings.SENDGRID_REMINDER_TEMPLATE_ID:
        logger.error("SENDGRID_REMINDER_TEMPLATE_ID no configurada en settings.py")
        return False

    ticket_url = ""
    try:
        if es_para_admin:
            ticket_url = settings.SITE_URL + reverse('tickets:admin_ticket_detail', kwargs={'ticket_id': ticket.id})
        else:
            ticket_url = settings.SITE_URL + reverse('tickets:ticket_detalle', kwargs={'id': ticket.id})
    except Exception as e:
        logger.error(f"Error generando ticket_url para ticket {ticket.id}: {e}")
        ticket_url = settings.SITE_URL # Fallback a la URL base del sitio

    dynamic_template_data = {
        # 'nombre_destinatario': destinatario_nombre, # AUN NO SE AGREGA BIENVENIDA
        'ticket_id': ticket.id,
        'ticket_subject': ticket.motivo,
        'created_date': ticket.fecha_creacion.strftime('%d/%m/%Y %I:%M %p') if ticket.fecha_creacion else 'N/A',
        'priority': ticket.get_id_prioridad_display() if ticket.id_prioridad else 'No asignada',
        'priority_color': Tickets.PRIORITY_COLOR_MAP.get(ticket.id_prioridad,Tickets.PRIORITY_COLOR_MAP[None]),
        'ticket_message': ultimo_mensaje_relevante if ultimo_mensaje_relevante else "No hay mensajes recientes del analista.",
        'ticket_url': ticket_url,
        'tiempo_inactivo': tiempo_inactivo,
    }

    mensaje = Mail(
        from_email=settings.SENDGRID_FROM_EMAIL,
        to_emails=destinatario_email,
    )
    mensaje.template_id = settings.SENDGRID_REMINDER_TEMPLATE_ID
    mensaje.dynamic_template_data = dynamic_template_data

    try:
        sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sg.send(mensaje)
        logger.info(f"Correo de recordatorio (plantilla) enviado a {destinatario_email} para ticket {ticket.id}. Status code: {response.status_code}")
        return True
    except Exception as e:
        logger.error(f"Error al enviar correo de recordatorio (plantilla) a {destinatario_email} para ticket {ticket.id}: {e}", exc_info=True)
        return False

def procesar_recordatorios_tickets():
    """
    Verificar los tickets "En Progreso" Y envia recordatorios si es necesario.
    Esta función debería ser llamada por una tarea programada diariamente.
    """
    
    ahora = timezone.now()
    # La línea de abajo define el umbral de inactividad.
    limite_tiempo = ahora - timedelta(hours=8) # LIMITE DE 8 HORAS

    tickets_en_progreso = Tickets.objects.filter(id_estado='en_progreso')

    logger.info(f"Procesando recordatorios para {tickets_en_progreso.count()} tickets en progreso.")
    
    for ticket in tickets_en_progreso:
        ultima_actividad_fecha = None
        ultimo_comentarista_fue_colaborador = False # PARA SABER A QUIEN NOTIFICAR
        logger.debug(f"Procesando ticket {ticket.id}")

        ultimo_mensaje_texto = "No hay comentarios recientes."

        # OBTENER LOS ÚLTIMOS DOS COMENTARIOS PARA VALIDAR SI ES DEL SISTEMA Y EL CONTEXTO
        comentarios_recientes = Ticket_comentarios.objects.filter(id_ticket=ticket).order_by('-hora_comentario')[:2]

        ultimo_comentario = comentarios_recientes[0] if comentarios_recientes else None
        penultimo_comentario = comentarios_recientes[1] if len(comentarios_recientes) > 1 else None

        if ultimo_comentario:
            ultima_actividad_fecha = ultimo_comentario.hora_comentario
            logger.debug(f"Ticket ID: {ticket.id} - Último comentario encontrado. Fecha: {ultima_actividad_fecha}")
            if ultimo_comentario.autor is None:
                # VALIDAR QUE PERSONA ESCRIBIÓ ANTES DEL MENSAJE DEL SISTEMA
                if penultimo_comentario:
                    if penultimo_comentario.autor == ticket.usuario: #* // EL COLABORADOR ESCRIBIÓ ANTES DEL SISTEMA
                        ultimo_comentarista_fue_colaborador = True #* // EL RECORDATORIO ES PARA EL ADMINISTRADOR
                    elif penultimo_comentario.autor == ticket.asignado_a: #? // EL ADMINISTRADOR ESCRIBIÓ ANTES DEL SISTEMA
                        ultimo_comentarista_fue_colaborador = False #? // EL RECORDATORIO ES PARA EL COLABORADOR
                    else: #? Si el penultimo es default o admin
                        ultimo_comentarista_fue_colaborador = True
                    ultimo_mensaje_texto = penultimo_comentario.detalle_comentario
                else: # SI NO HAY PENULTIMO, SOLO MENSAJE Y DETALLE ORIGINAL
                    ultimo_comentarista_fue_colaborador = True #* // RECORDATORIO PARA EL ADMIN
                    ultimo_mensaje_texto = ticket.detalle
            elif ultimo_comentario.autor == ticket.usuario: #? // EL ULTIMO COMENTARIO ES DEL COLABORADOR
                ultimo_comentarista_fue_colaborador = True
                ultimo_mensaje_texto = ultimo_comentario.detalle_comentario
            elif ultimo_comentario.autor == ticket.asignado_a:
                ultimo_comentarista_fue_colaborador = False
                ultimo_mensaje_texto = ultimo_comentario.detalle_comentario

        # SI NO HAY COMENTARIOS USAR FECHA DE ASIGNACIÓN ( SI EL ADMINISTRADOR LO TOMÓ PERO NO COMENTÓ)
        elif ticket.fecha_asignacion:
            ultima_actividad_fecha = ticket.fecha_asignacion
            logger.debug(f"Ticket ID: {ticket.id} - No hay comentarios, usando fecha_asignacion. Fecha: {ultima_actividad_fecha}")
            # SI EL TOMÓ EL TICKET EL ADMIN DEBERÁ CONTINUAR Y RESPONDER, SI EL ADMIN RESPONDIÓ EL RECORDATORIO ES PARA EL COLABORADOR
            # SI EL ADMINISTRADOR TOMÓ EL CASO PERO NO RESPONDIÓ EL RECORDATORIO ES PARA EL ADMINISTRADOR
            ultimo_comentarista_fue_colaborador = True

        # EN CASO DE NO HABER COMENTARIOS NI FECHA DE ASIGNACIÓN, SE USARÁ LA FECHA DE CREACIÓN
        else:
            ultima_actividad_fecha = ticket.fecha_creacion
            logger.debug(f"Ticket ID: {ticket.id} - No hay comentarios ni fecha_asignacion, usando fecha_creacion. Fecha: {ultima_actividad_fecha}")
            # SI SOLO SE CREÓ Y ESTÁ EN PROCESO EL RECORDATORIO ES PARA EL ADMIN
            ultimo_comentarista_fue_colaborador = True

        logger.debug(f"Ticket ID: {ticket.id} - Última actividad encontrada. Fecha: {ultima_actividad_fecha}")
        logger.debug(f"Ticket ID: {ticket.id} - Limite de tiempo para recordatorio: {limite_tiempo}")

        if ultima_actividad_fecha and ultima_actividad_fecha < limite_tiempo:
            """
            diferencia = ahora - ultima_actividad_fecha
            horas_inactivo = int(diferencia.total_seconds() // 3600)
            tiempo_mensaje = f"{horas_inactivo} horas"
            """

            logger.info(f"Ticket ID: {ticket.id} - CALIFICA para recordatorio...")
            destinatario_email = None
            destinatario_nombre = None
            es_para_admin = False
            mensaje_para_plantilla = ultimo_mensaje_texto
            
            
    # tiempo_inactivo ya no se calcula, se pasa el default "8 horas" del parámetro
            
            """
            if horas_inactivo < 24:
                tiempo_mensaje = f"{horas_inactivo} horas"
            elif horas_inactivo < 48:
                dias = horas_inactivo // 24
                horas_restantes = horas_inactivo % 24
                if horas_restantes > 0:
                    tiempo_mensaje = f"{dias} día y {horas_restantes} horas"
                else:
                    tiempo_mensaje = f"{dias} día"
            else:
                dias = horas_inactivo // 24
                horas_restantes = horas_inactivo % 24
                if horas_restantes > 0:
                    tiempo_mensaje = f"{dias} días y {horas_restantes} horas"
                else:
                    tiempo_mensaje = f"{dias} días"

            """
            if ultimo_comentarista_fue_colaborador:
                # RECORDATORIO PARA EL ADMIN ASIGNADO
                if ticket.asignado_a and ticket.asignado_a.email:
                    destinatario_email = ticket.asignado_a.email
                    #* EL NOMBRE DEL DESTINATARIO ES DEL ADMINISTRADOR
                    destinatario_nombre = ticket.asignado_a.nombre
                    es_para_admin = True
                    # mensaje_para_plantilla = ultimo_mensaje_texto
                    logger.info(f"Ticket {ticket.id}: Recordatorio para admin {destinatario_nombre} enviado a {destinatario_email}. Última actividad del colaborador")
                else:
                    logger.warning(f"Ticket {ticket.id}: Admin asignado no tiene email o no está asignado. No se enviará recordatorio.")
            else:
                # RECORDATORIO PARA EL COLABORADOR
                if ticket.usuario and ticket.usuario.email:
                    destinatario_email = ticket.usuario.email
                    #? EL NOMBRE DEL DESTINATARIO ES DEL COLABORADOR
                    destinatario_nombre = ticket.usuario.nombre
                    es_para_admin = False
                    # mensaje_para_plantilla = ultimo_mensaje_texto
                    logger.info(f"Ticket {ticket.id}: Recordatorio para colaborador {destinatario_nombre} enviado a {destinatario_email}. Última actividad del admin")
                else:
                    logger.warning(f"Ticket {ticket.id}: Usuario creador no tiene email. No se enviará recordatorio.")

            if destinatario_email:
                enviar_correo_recordatorio(
                    destinatario_email,
                    destinatario_nombre,
                    ticket,
                    mensaje_para_plantilla,
                    es_para_admin = es_para_admin,
                    #tiempo_inactivo=tiempo_mensaje 
                )
        elif ultima_actividad_fecha:
            # logger.info(f"Ticket {ticket.id}: Última actividad fue el {ultima_actividad_fecha}, dentro del límite de 24 horas.")
            # Ajustar el mensaje de log para reflejar el tiempo de prueba
            logger.info(f"Ticket {ticket.id}: Última actividad ({ultima_actividad_fecha}) es más reciente que el límite ({limite_tiempo}). No se envía recordatorio.")
        else:
            logger.warning(f"Ticket {ticket.id}: No se puede determinar la fecha de última actividad")
