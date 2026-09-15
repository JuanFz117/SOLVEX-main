from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.views import PasswordChangeView
from django.http import HttpResponseNotAllowed, HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils import timezone
from datetime import datetime, timedelta
from django.db.models import ExpressionWrapper, F, DurationField, Avg, Count, Q, Max
from django.db.models.functions import Coalesce
from django.core.paginator import Paginator
from django.urls import reverse, reverse_lazy
from typing import Any

# ---- IMPORTACIONES PARA CHANNELS (WebSockets) ----
from channels.layers import get_channel_layer  # type: ignore
from asgiref.sync import async_to_sync
import logging

# ---- IMPORTACIONES ADICIONALES ----
from weasyprint import HTML
from django.conf import settings
from apps.tickets.models import Tickets, Ticket_comentarios,MotivoCierre,TipoSoporte
import io
import base64
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
matplotlib.use('Agg')

import os


def logo_base64(nombre='SOLVEX_HD.png'):
    ruta = os.path.join(settings.BASE_DIR, 'static', 'images', nombre)
    if os.path.exists(ruta):
        with open(ruta, 'rb') as f:
            return f'data:image/png;base64,{base64.b64encode(f.read()).decode("utf-8")}'
    return None




from .forms import CambiarContraseñaForm
from apps.usuario.models import Usuario
from apps.usuario.email_sengrid import enviar_correo_notificacion

logger = logging.getLogger(__name__)


def get_paginated_queryset(queryset: Any, request, per_page: int = 4) -> tuple:
    """Helper para paginar un queryset."""
    paginator = Paginator(queryset, per_page)
    pagina = request.GET.get("page") or 1
    posts = paginator.get_page(pagina)
    current_page = int(pagina)
    paginas = range(1, posts.paginator.num_pages + 1)
    return posts, current_page, paginas


# ================================================================
# FUNCIONES DE VERIFICACIÓN DE ROL
# ================================================================
# Usadas como predicado en @user_passes_test.
# Usan las properties del modelo Usuario para no duplicar lógica.
# ================================================================

def es_admin_o_superadmin(user):
    """True si el usuario autenticado es admin o superadmin."""
    return user.is_authenticated and user.es_admin_tipo


def es_superadmin(user):
    """True si el usuario autenticado es superadmin."""
    return user.is_authenticated and user.es_superadmin_tipo


# ================================================================
# FUNCIONES AUXILIARES DE SEGURIDAD
# ================================================================
# Evitan errores al acceder a atributos de usuario que podrían
# ser None o no existir en casos extremos.
# ================================================================

def _get_safe_username(user):
    """Retorna el username del usuario o 'Usuario Desconocido' si falla."""
    if user and hasattr(user, 'username') and user.username:
        return str(user.username)
    return 'Usuario Desconocido'


def _get_safe_user_nombre(user):
    """Retorna el nombre completo del usuario o su username como fallback."""
    if user and hasattr(user, 'nombre') and user.nombre:
        return str(user.nombre)
    return _get_safe_username(user)


# ================================================================
# FUNCIONES AUXILIARES DE WEBSOCKET Y COMENTARIOS DE SISTEMA
# ================================================================
# Centralizan el envío de mensajes por WebSocket y la creación
# de comentarios automáticos del sistema (autor=None).
# ================================================================

def _save_system_comment_sync(ticket_id, message_text):
    """
    Guarda un comentario de sistema (autor=None) de forma síncrona.
    Los comentarios de sistema registran acciones como tomar,
    reasignar o cerrar un ticket en el historial del chat.
    """
    try:
        ticket = Tickets.objects.get(id=ticket_id)
        comentario_obj = Ticket_comentarios.objects.create(
            id_ticket=ticket,
            autor=None,
            detalle_comentario=message_text
        )
        logger.info(f"Comentario de sistema guardado para ticket {ticket_id}: {message_text}")
        return comentario_obj
    except Tickets.DoesNotExist:
        logger.error(f"Ticket {ticket_id} no encontrado al guardar comentario de sistema.")
    except Exception as e:
        logger.error(f"Error en _save_system_comment_sync para ticket {ticket_id}: {e}", exc_info=True)
    return None


def _send_channel_message(ticket_id, payload_type, data_dict):
    """
    Envía un mensaje al grupo WebSocket del ticket específico.
    Usado para notificar cambios de estado en tiempo real
    a todos los usuarios conectados al chat de ese ticket.
    """
    channel_layer = get_channel_layer()
    group_name = f'ticket_{ticket_id}'
    message_payload = {'type': payload_type}
    message_payload.update(data_dict)
    async_to_sync(channel_layer.group_send)(group_name, message_payload)
    logger.info(f"Mensaje tipo '{payload_type}' enviado al grupo {group_name}.")


def _send_admin_dashboard_update(target_group_suffix, event_type, data_dict):
    """
    Envía una notificación al dashboard de administradores vía WebSocket.
    Usado cuando se crea un nuevo ticket para que aparezca en tiempo
    real en el dashboard sin necesidad de recargar la página.
    """
    channel_layer = get_channel_layer()
    group_name = f'admin_dashboard_{target_group_suffix}'
    message_payload = {
        'type': event_type,
        'ticket_data': data_dict
    }
    async_to_sync(channel_layer.group_send)(group_name, message_payload)
    ticket_id_log = data_dict.get('id', 'N/A') if isinstance(data_dict, dict) else 'N/A'
    logger.info(f"Notificación '{event_type}' enviada al grupo {group_name} para ticket {ticket_id_log}.")


def _notify_system_comment(ticket_id, message_text):
    """
    Guarda un comentario de sistema en la base de datos.
    Punto de entrada unificado para registrar acciones automáticas.
    """
    _save_system_comment_sync(ticket_id, message_text)


# ================================================================
# VISTAS DE AUTENTICACIÓN Y REDIRECCIÓN
# ================================================================

@login_required
def post_login_redirect(request):
    """
    Redirige al usuario a su dashboard según su rol después del login.
    Usa la property get_dashboard_url del modelo Usuario para
    eliminar la lógica de redirección quemada con múltiples if/elif.
    """
    return redirect(request.user.get_dashboard_url)


@login_required
def password_change_check(request):
    """
    Verifica si el usuario debe cambiar su contraseña al ingresar.
    Si debe_cambiar_contrasena es True, lo redirige al formulario.
    De lo contrario, lo redirige a su dashboard correspondiente.
    """
    if request.user.debe_cambiar_contrasena:
        return redirect('usuario:cambiar_contrasena')
    return post_login_redirect(request)


@login_required
def collab_dashboard(request):
    stats = Tickets.objects.filter(usuario=request.user).aggregate(
        total=Count('id'),
        abiertos=Count('id', filter=Q(id_estado__id_estado='abierto')),
        en_progreso=Count('id', filter=Q(id_estado__id_estado='en_progreso')),
        cerrados=Count('id', filter=Q(id_estado__id_estado='cerrado')),
    )

    tickets_recientes = Tickets.objects.filter(usuario=request.user).annotate(
        ultima_actividad=Coalesce(
            Max('Comentarios__hora_comentario'),
            'fecha_creacion'
        )
    ).order_by('-ultima_actividad')[:5]

    return render(request, 'usuario/collab_dashboard.html', {
        'stats': stats,
        'tickets_recientes': tickets_recientes,
    })


class CambiarContrasenaView(LoginRequiredMixin, PasswordChangeView):
    """
    Vista para cambiar la contraseña del usuario autenticado.
    Al cambiar exitosamente, marca debe_cambiar_contrasena=False
    y redirige al login para que inicie sesión con la nueva contraseña.
    """
    template_name = 'usuario/cambiar_contrasena.html'
    form_class = CambiarContraseñaForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user_to_update = form.user
        # Guarda la nueva contraseña
        super().form_valid(form)
        # Marca que ya no necesita cambiar la contraseña
        if hasattr(user_to_update, 'debe_cambiar_contrasena'):
            user_to_update.debe_cambiar_contrasena = False
            user_to_update.save(update_fields=['debe_cambiar_contrasena'])
        success_url = reverse('login') + '?success_message=Contraseña cambiada con éxito. Por favor, inicie sesión nuevamente.'
        return redirect(success_url)


# ================================================================
# VISTAS DEL ADMINISTRADOR
# ================================================================

@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def admin_dashboard(request):
    """
    Dashboard principal del administrador.
    Muestra los tickets activos (abiertos y en progreso) de su categoría.
    """
    admin_user = request.user

    admin_categorias = list(admin_user.categoria.values_list('nombre', flat=True))
    if not admin_categorias:
        admin_categorias = ['']

    tickets = Tickets.objects.abiertos_por_categoria(admin_categorias)
    conteos = Tickets.conteos_por_categoria(admin_categorias)

    paginator = Paginator(tickets, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'admin/admin.html', {
        'admin_user': admin_user,
        'page_obj': page_obj,
        # Headers desde el modelo
        'dashboard_headers': Tickets.TICKET_ADMIN_HEADERS,
        'tickets_abiertos_count': conteos['abiertos'],
        'tickets_en_progreso_count': conteos['en_progreso'],
        'tickets_cerrado_count': conteos['cerrado'],
        # Property del modelo en vez de llamar es_superadmin(request.user)
        'es_superadmin': admin_user.es_superadmin_tipo,
    })


@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def tickets_page_admin(request):
    """
    Historial de tickets resueltos del administrador con filtros.
    Solo muestra tickets cerrados de su categoría.
    """
    usuario_actual = request.user

    admin_categorias = list(usuario_actual.categoria.values_list('nombre', flat=True))
    if not admin_categorias:
        admin_categorias = ['']

    tickets = Tickets.objects.filter(id_estado__id_estado='cerrado').filter(
        tipo_soporte__nombre__in=admin_categorias
    )

    q = request.GET.get('q', '')
    if q:
        if q.isdigit():
            tickets = tickets.filter(id=int(q))
        else:
            tickets = tickets.filter(motivo__icontains=q)

    fecha_desde = request.GET.get('fecha_desde', '')
    fecha_hasta = request.GET.get('fecha_hasta', '')
    if fecha_desde:
        tickets = tickets.filter(fecha_creacion__gte=fecha_desde)
    if fecha_hasta:
        tickets = tickets.filter(fecha_creacion__lte=f'{fecha_hasta} 23:59:59')

    tickets = tickets.order_by('-fecha_creacion')
    posts2, current_page, paginas = get_paginated_queryset(tickets, request, per_page=10)

    return render(request, 'admin/tickets_admin.html', {
        'posts2': posts2,
        'colaborador': usuario_actual,
        'q': q,
        'fecha_desde': fecha_desde,
        'fecha_hasta': fecha_hasta,
        'tickets_generales2': Tickets.TICKET_ADMIN_CERRADO_HEADERS,
    })


@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def mis_tickets_asignados(request):
    tickets = Tickets.objects.filter(
        id_estado__id_estado='en_progreso',
        asignado_a=request.user
    ).order_by('-fecha_asignacion')

    return render(request, 'admin/tickets_asignados.html', {
        'admin_user': request.user,
        'tickets_asignados': tickets,
    })


@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def tomar_ticket(request, ticket_id):
    """
    Permite a un admin tomar un ticket abierto.
    Cambia el estado a en_progreso, lo asigna al admin
    y notifica por WebSocket a todos los usuarios del chat.
    Solo acepta método POST.
    """
    ticket = get_object_or_404(Tickets, id=ticket_id)

    if ticket.id_estado_id != 'abierto': 
        messages.warning(request, 'El ticket ya no se encuentra abierto.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    ticket.id_estado_id = 'en_progreso'  
    
    ticket.fecha_asignacion = timezone.now()
    ticket.asignado_a = request.user
    
    ticket.save()

    # Notificar al colaborador que su ticket fue asignado
    safe_user_nombre = _get_safe_user_nombre(request.user)
    if ticket.usuario and ticket.usuario.email:
        enviar_correo_notificacion('update', ticket, {
            'destinatario_email': ticket.usuario.email,
            'admin_nombre': safe_user_nombre,
            'comentario': '',
            'es_tomado': True,
            'es_para_admin': False,
        })

    # Registrar acción en el historial del chat
    safe_username = _get_safe_username(request.user)
    message = f'Ticket tomado por {safe_username}.'
    _notify_system_comment(ticket_id, message)

    # Notificar por WebSocket a todos los conectados al chat
    system_message_data = {
        'author': 'Sistema',
        'message': message,
        'timestamp': timezone.now().isoformat(),
        'is_system': True,
    }
    
    _send_channel_message(ticket_id, 'ticket_status_update', {
        'ticket_id': ticket_id,
        # Enviamos el string 'en_progreso' para que coincida con lo que tu JS está validando
        'new_status_value': ticket.id_estado_id, 
        'new_status_display': ticket.id_estado_id, 
        'asignado_a_username': _get_safe_username(ticket.asignado_a),
        'system_message': system_message_data,
    })

    success_url = reverse('tickets:admin_ticket_detail', kwargs={'ticket_id': ticket_id})
    return redirect(f'{success_url}?success_message=Ticket tomado exitosamente.')


@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def reasignar_ticket(request, ticket_id):
    """
    Permite reasignar un ticket a otro tipo de soporte.
    Limpia la asignación actual y devuelve el ticket a estado abierto
    para que otro admin de la categoría destino lo tome.
    Solo acepta método POST.
    """
    ticket = get_object_or_404(Tickets, id=ticket_id)

    if ticket.id_estado_id == 'cerrado':
        messages.warning(request, 'No se puede reasignar un ticket cerrado.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    nuevo_tipo_soporte = request.POST.get('tipo_soporte')
    comentario_reasignacion = request.POST.get('comentario')

    if not nuevo_tipo_soporte:
        messages.error(request, 'Por favor, selecciona un nuevo tipo de soporte.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    tipo_anterior = ticket.tipo_soporte

    # Reasignar: cambiar categoría, limpiar asignación y reabrir
    ticket.tipo_soporte_id = nuevo_tipo_soporte
    ticket.asignado_a = None
    ticket.id_estado_id = 'abierto'
    ticket.fecha_asignacion = None
    ticket.save()

    # Notificar a los admins de la nueva categoría por email
    safe_user_nombre = _get_safe_user_nombre(request.user)
    nuevos_admins = Usuario.objects.filter(
        rol='admin',
        categoria=ticket.tipo_soporte
    ).exclude(email__isnull=True).exclude(email='')
    for admin in nuevos_admins:
        enviar_correo_notificacion('update', ticket, {
            'destinatario_email': admin.email,
            'admin_nombre': safe_user_nombre,
            'comentario': comentario_reasignacion or '',
            'soporte_anterior': tipo_anterior.nombre if tipo_anterior else '',
            'soporte_nuevo': ticket.tipo_soporte.nombre if ticket.tipo_soporte else '',
            'es_reasignacion': True,
            'es_para_admin': True,
        })

    # Registrar acción en el historial del chat
    detalle_historial = f"Ticket reasignado de '{tipo_anterior}' a '{ticket.tipo_soporte.nombre}' por {safe_user_nombre}"
    if comentario_reasignacion:
        detalle_historial += f'. Motivo: {comentario_reasignacion}'

    _notify_system_comment(ticket_id, detalle_historial)

    system_message_data = {
        'author': 'Sistema',
        'message': detalle_historial,
        'timestamp': timezone.now().isoformat(),
        'is_system': True,
    }
    _send_channel_message(ticket_id, 'ticket_status_update', {
        'ticket_id': ticket_id,
        'new_status_value': ticket.id_estado_id,
        'new_status_display': ticket.id_estado_id,
        'asignado_a_username': None,
        'system_message': system_message_data,
    })

    success_url = reverse('usuario:admin_dashboard')
    return redirect(f'{success_url}?success_message=Ticket reasignado exitosamente.')


@login_required
@user_passes_test(es_admin_o_superadmin, login_url='login')
def cerrar_ticket(request, ticket_id):
    """
    Permite a un admin cerrar un ticket en progreso.
    Requiere seleccionar un motivo de cierre.
    Solo acepta método POST.
    """
    ticket = get_object_or_404(Tickets, id=ticket_id)

    if ticket.id_estado_id== 'cerrado':
        messages.warning(request, 'El ticket ya se encuentra cerrado.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    if ticket.id_estado_id == 'abierto':
        messages.warning(request, 'No se puede cerrar un ticket sin haberlo tomado primero.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    motivo_cierre = request.POST.get('motivo_cierre')
    comentario_adicional = request.POST.get('comentario-cierre')

    if not motivo_cierre:
        messages.error(request, 'Debe seleccionar un motivo de cierre.')
        return redirect('tickets:admin_ticket_detail', ticket_id=ticket_id)

    # Cerrar el ticket
    ticket.id_estado_id = 'cerrado'
    ticket.motivo_cierre_id = motivo_cierre
    ticket.fecha_cierre = timezone.now()
    ticket.save()

    # Notificar al colaborador por email
    safe_user_nombre = _get_safe_user_nombre(request.user)
    enviar_correo_notificacion('cerrado', ticket, {
        'admin_nombre': safe_user_nombre,
        'comentario_cierre': comentario_adicional or '',
    })

    # Registrar acción en el historial del chat
    detalle_historial = f'Ticket cerrado por {safe_user_nombre}. Motivo: {ticket.motivo_cierre.nombre}'
    if comentario_adicional:
        detalle_historial += f'. Comentario de cierre: {comentario_adicional}'

    _notify_system_comment(ticket_id, detalle_historial)

    system_message_data = {
        'author': 'Sistema',
        'message': detalle_historial,
        'timestamp': timezone.now().isoformat(),
        'is_system': True,
    }
    _send_channel_message(ticket_id, 'ticket_status_update', {
        'ticket_id': ticket_id,
        'new_status_value': ticket.id_estado_id,
        'new_status_display': ticket.id_estado_id,
        'asignado_a_username': _get_safe_username(ticket.asignado_a),
        'system_message': system_message_data,
    })

    success_url = reverse('tickets:admin_ticket_detail', kwargs={'ticket_id': ticket_id})
    return redirect(f'{success_url}?success_message=Ticket cerrado exitosamente.')


# ================================================================
# VISTAS DEL SUPERADMIN
# ================================================================

@login_required
@user_passes_test(es_superadmin, login_url='login')
def superadmin_dashboard(request):
    """
    Dashboard del superadmin con visibilidad total de todos los tickets.
    Usa métodos del modelo para conteos y consultas, eliminando
    los múltiples filter().count() quemados que había antes.
    """
    # Una sola query con agregaciones reemplaza 3 queries separados
    conteos = Tickets.conteos_superadmin()

    # Método del manager reemplaza Tickets.objects.all().order_by(...)
    todos = Tickets.objects.todos_ordenados()

    paginator = Paginator(todos, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'superadmin/superadmin_dashboard.html', {
        'superadmin_user': request.user,
        'page_obj': page_obj,
        # Headers desde el modelo, no quemados en la vista
        'dashboard_headers': Tickets.TICKET_SUPERADMIN_HEADERS,
        'tickets_abiertos_count': conteos['abiertos'],
        'tickets_en_progreso_count': conteos['en_progreso'],
        'tickets_cerrado_count': conteos['cerrado'],
    })


@login_required
@user_passes_test(es_superadmin, login_url='login')
def reporte_superadmin(request):
    """
    Vista para generar y descargar reportes en PDF.
    Usa el método get_areas_para_reporte() del modelo para obtener
    las áreas disponibles en vez de hacer dos queries manuales.
    """
    context = {
        'superadmin_user': request.user,
        'fecha_hoy': timezone.now().date(),
        # Choices desde el modelo, no quemados en la vista
        'motivo_cierre_choices': MotivoCierre.objects.all(),
        # Método del modelo reemplaza las dos queries manuales de agencias y áreas
        'area_agencia_choices': Tickets.get_areas_para_reporte(),
        'categoria_choices': TipoSoporte.objects.all()
    }

    reporte_data = {}
    grafico_mensual_b64 = None

    if request.method == 'GET' and 'generar_pdf' in request.GET:

        # ---- Obtener filtros del request ----
        fecha_inicio_str = request.GET.get('fecha_inicio')
        fecha_fin_str = request.GET.get('fecha_fin')
        area_seleccionada = request.GET.get('area_agencia')
        motivo_cierre_filtro = request.GET.get('motivo_cierre')
        categoria_filtro = request.GET.get('categoria')
        generar_grafico = request.GET.get('generar_grafico', '').lower() == 'true'

        # ---- Base de tickets a filtrar ----
        tickets_base = Tickets.objects.all()

        # ---- Filtro por fecha inicio ----
        fecha_inicio = None
        if fecha_inicio_str:
            try:
                fecha_inicio_date = datetime.strptime(fecha_inicio_str, '%Y-%m-%d').date()
                fecha_inicio = fecha_inicio_date
                fecha_inicio_dt = datetime.combine(fecha_inicio_date, datetime.min.time())
                if settings.USE_TZ:
                    fecha_inicio_dt = timezone.make_aware(
                        fecha_inicio_dt, timezone.get_default_timezone()
                    )
                tickets_base = tickets_base.filter(fecha_creacion__gte=fecha_inicio_dt)
            except ValueError:
                messages.error(request, f'Formato de fecha inválido para inicio: {fecha_inicio_str}')
            except Exception as e:
                messages.error(request, f'Error al filtrar por fecha de inicio: {e}')

        # ---- Filtro por fecha fin ----
        fecha_fin = None
        if fecha_fin_str:
            try:
                fecha_fin_date = datetime.strptime(fecha_fin_str, '%Y-%m-%d').date()
                fecha_fin = fecha_fin_date
                fecha_fin_dt = datetime.combine(fecha_fin_date, datetime.max.time())
                if settings.USE_TZ:
                    fecha_fin_dt = timezone.make_aware(
                        fecha_fin_dt, timezone.get_default_timezone()
                    )
                tickets_base = tickets_base.filter(fecha_creacion__lte=fecha_fin_dt)
            except ValueError:
                messages.error(request, f'Formato de fecha inválido para fin: {fecha_fin_str}')
            except Exception as e:
                messages.error(request, f'Error al filtrar por fecha de fin: {e}')

        # ---- Filtro por área/agencia ----
        if area_seleccionada:
            tickets_base = tickets_base.filter(
            Q(agencia_corresponsal__nombre=area_seleccionada) | Q(administrativa__nombre=area_seleccionada)
)

        # ---- Filtro por categoría ----
        if categoria_filtro:
            tickets_base = tickets_base.filter(tipo_soporte=categoria_filtro)

        reporte_data['filtro_aplicados'] = {
            'fecha_inicio': fecha_inicio,
            'fecha_fin': fecha_fin,
            'area_agencia': area_seleccionada,
            'motivo_cierre': motivo_cierre_filtro,
            'categoria': categoria_filtro,
        }

        # ---- Reporte 1: Conteo por estado ----
        reporte_data['conteo_estados'] = {
            'abierto': tickets_base.filter(id_estado='abierto').count(),
            'en_progreso': tickets_base.filter(id_estado='en_progreso').count(),
            'cerrado': tickets_base.filter(id_estado='cerrado').count(),
        }

        # ---- Reporte 2: Promedio de solución ----
        tickets_cerrados_promedio = tickets_base.filter(
            id_estado='cerrado',
            fecha_cierre__isnull=False,
            fecha_creacion__isnull=False
        )
        diferencias_tiempo = ExpressionWrapper(
            F('fecha_cierre') - F('fecha_creacion'),
            output_field=DurationField()
        )
        promedio_resultado = tickets_cerrados_promedio.annotate(
            tiempo_solucion=diferencias_tiempo
        ).aggregate(promedio=Avg('tiempo_solucion'))
        reporte_data['promedio_solucion'] = promedio_resultado['promedio']
        
        
        # ---- Reporte 3: Consolidado por agencia y área ----
        reporte_data['consolidado_agencia'] = tickets_base.exclude(
            agencia_corresponsal__isnull=True
        ).exclude(
            # Viajamos a través de la relación al campo de texto (ej: nombre)
            agencia_corresponsal__nombre__iexact='No Aplica' 
        ).values( 
            'agencia_corresponsal__nombre'
        ).annotate(
            count=Count('id')
        ).order_by('-count')


        reporte_data['consolidado_administrativa'] = tickets_base.exclude(
            administrativa__isnull=True
        ).exclude(
            administrativa__nombre__iexact='No Aplica'
        ).values(
            'administrativa__nombre'
        ).annotate(
            count=Count('id')
        ).order_by('-count')

        # ---- Reporte 4: Por motivo de cierre ----
        tickets_para_motivo = tickets_base.filter(id_estado='cerrado')

        if motivo_cierre_filtro:
            tickets_para_motivo = tickets_para_motivo.filter(motivo_cierre=motivo_cierre_filtro)
            
            motivo_obj = MotivoCierre.todos.filter(id=motivo_cierre_filtro).first()
            nombre_motivo = motivo_obj.nombre if motivo_obj else motivo_cierre_filtro
            
            reporte_data['conteo_motivo_cierre'] = {
                'motivo': nombre_motivo,
                'cantidad': tickets_para_motivo.count(),
            }
        else:
            motivos_raw = tickets_para_motivo.values('motivo_cierre').annotate(
                cantidad=Count('id')
            ).order_by('motivo_cierre')
            
            # 2. Creamos un diccionario real {id: nombre} consultando el modelo MotivoCierre
            motivos_map = dict(MotivoCierre.todos.values_list('id', 'nombre'))
            
            reporte_data['conteo_todos_motivos'] = [
                {
                    # Buscamos el ID en nuestro mapa de motivos de la base de datos
                    'motivo': motivos_map.get(item['motivo_cierre'], str(item['motivo_cierre'])),
                    'cantidad': item['cantidad']
                }
                for item in motivos_raw if item['motivo_cierre']
            ]

        # ---- Reporte 5: Por categoría ----
        total_tickets = reporte_data['conteo_estados']['abierto'] + reporte_data['conteo_estados']['en_progreso'] + reporte_data['conteo_estados']['cerrado']
        reporte_data['total_tickets'] = total_tickets
        reporte_data['periodo_descripcion'] = ''
        if fecha_inicio and fecha_fin:
            reporte_data['periodo_descripcion'] = f"{fecha_inicio.strftime('%d/%m/%Y')} — {fecha_fin.strftime('%d/%m/%Y')}"
        elif fecha_inicio:
            reporte_data['periodo_descripcion'] = f"Desde {fecha_inicio.strftime('%d/%m/%Y')}"
        elif fecha_fin:
            reporte_data['periodo_descripcion'] = f"Hasta {fecha_fin.strftime('%d/%m/%Y')}"

        if categoria_filtro:
            
            categoria_obj = TipoSoporte.todos.filter(id=categoria_filtro).first()
            nombre_categoria = categoria_obj.nombre if categoria_obj else categoria_filtro
            
            reporte_data['filtro_aplicados']['categoria'] = nombre_categoria

            reporte_data['conteo_categoria'] = {
                'categoria': nombre_categoria,
                'cantidad': tickets_base.count(),
            }
        else:
            raw_categorias = tickets_base.values(
                'tipo_soporte', 
                'tipo_soporte__nombre'
            ).annotate(
                cantidad=Count('id')
            ).order_by('tipo_soporte__nombre')
            reporte_data['conteo_todas_categorias'] = [
                {
                    'nombre': item['tipo_soporte__nombre'] or f"ID {item['tipo_soporte']}",
                    'cantidad': item['cantidad'],
                    'porcentaje': round(item['cantidad'] / total_tickets * 100, 1) if total_tickets else 0,
                }
                for item in raw_categorias
            ]

        # ---- Reporte 6: Por prioridad ----
        if hasattr(tickets_base.first(), 'id_prioridad') if tickets_base.exists() else False:
            prioridades_data = tickets_base.values('id_prioridad', 'id_prioridad__nombre').annotate(
                cantidad=Count('id')
            ).order_by('-cantidad')
            reporte_data['conteo_prioridades'] = [
                {
                    'prioridad': p['id_prioridad__nombre'] or 'Sin prioridad',
                    'cantidad': p['cantidad'],
                    'porcentaje': round(p['cantidad'] / total_tickets * 100, 1) if total_tickets else 0
                }
                for p in prioridades_data if p['id_prioridad']
            ]

        # ---- Reporte 7: Tickets por usuario ----
        usuarios_data = tickets_base.values('usuario__username').annotate(
            cantidad=Count('id')
        ).order_by('-cantidad')
        reporte_data['conteo_por_usuario'] = [
            {
                'usuario': u['usuario__username'] or 'Sistema',
                'cantidad': u['cantidad'],
                'porcentaje': round(u['cantidad'] / total_tickets * 100, 1) if total_tickets else 0
            }
            for u in usuarios_data[:15]
        ]

        # ---- Reporte 8: Métricas adicionales ----
        tickets_cerrados = tickets_base.filter(id_estado='cerrado')
        tickets_abiertos = tickets_base.filter(id_estado='abierto')
        tickets_progreso = tickets_base.filter(id_estado='en_progreso')

        # Tasa de cierre
        if total_tickets > 0:
            reporte_data['tasa_cierre'] = round(tickets_cerrados.count() / total_tickets * 100, 1)

        # Tickets sin asignar
        reporte_data['tickets_sin_asignar'] = tickets_abiertos.filter(asignado_a__isnull=True).count()

        # Tiempo promedio de asignación
        tickets_con_asignacion = tickets_base.exclude(fecha_asignacion__isnull=True).exclude(fecha_creacion__isnull=True)
        diff_asignacion = ExpressionWrapper(
            F('fecha_asignacion') - F('fecha_creacion'),
            output_field=DurationField()
        )
        prom_asignacion = tickets_con_asignacion.annotate(
            tiempo_asignacion=diff_asignacion
        ).aggregate(promedio=Avg('tiempo_asignacion'))
        if prom_asignacion['promedio']:
            total_seg = prom_asignacion['promedio'].total_seconds()
            if total_seg < 3600:
                reporte_data['promedio_asignacion'] = f"{int(total_seg // 60)} min"
            else:
                reporte_data['promedio_asignacion'] = f"{int(total_seg // 3600)}h {int((total_seg % 3600) // 60)}m"

        # Agregar porcentajes a conteo_todos_motivos
        if 'conteo_todos_motivos' in reporte_data:
            total_cerrados = tickets_cerrados.count()
            for item in reporte_data['conteo_todos_motivos']:
                item['porcentaje'] = round(item['cantidad'] / total_cerrados * 100, 1) if total_cerrados else 0

        # ---- Generar gráfico si se solicitó ----
        if generar_grafico:
            tickets_para_grafico = tickets_base
            if motivo_cierre_filtro:
                tickets_para_grafico = tickets_para_grafico.filter(
                    motivo_cierre=motivo_cierre_filtro, id_estado='cerrado'
                )
            grafico_mensual_b64 = generar_grafico_mensual(tickets_para_grafico)
            if grafico_mensual_b64 is None:
                messages.warning(request, 'No se pudo generar el gráfico por falta de datos.')

        # ---- Renderizar a PDF ----
        context['reporte_data'] = reporte_data
        context['grafico_mensual_b64'] = grafico_mensual_b64
        context['logo_b64'] = logo_base64()

        html_string = render_to_string('superadmin/reporte_template.html', context)
        try:
            html = HTML(string=html_string, base_url=request.build_absolute_uri())
            result = html.write_pdf()
            response = HttpResponse(result, content_type='application/pdf')
            timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
            response['Content-Disposition'] = f'attachment; filename="reporte_{timestamp}.pdf"'
            return response
        except Exception as e:
            logger.error(f'Error al generar el PDF: {e}', exc_info=True)
            messages.error(request, f'Error al generar el PDF: {e}')
            return render(request, 'superadmin/superadmin_reportes.html', context)

    return render(request, 'superadmin/superadmin_reportes.html', context)


# ================================================================
# FUNCIÓN DE GENERACIÓN DE GRÁFICOS (MODERNO)
# ================================================================
# Paleta Nord/Tailwind: colores sobrios y profesionales.
# Sin fondo gris, sin grid pesado, tipografía limpia.
# ================================================================

def generar_grafico_mensual(tickets_filtrados, titulo='Dashboard de Tickets'):
    COLORES = {
        'abierto': '#EF4444',
        'en_progreso': '#F59E0B',
        'cerrado': '#10B981',
        'default': '#94A3B8',
    }
    NOMBRES = {
        'abierto': 'Abierto',
        'en_progreso': 'En Progreso',
        'cerrado': 'Cerrado',
    }

    if not tickets_filtrados.exists():
        return None

    conteo = {
        'abierto': tickets_filtrados.filter(id_estado='abierto').count(),
        'en_progreso': tickets_filtrados.filter(id_estado='en_progreso').count(),
        'cerrado': tickets_filtrados.filter(id_estado='cerrado').count(),
    }
    conteo = {k: v for k, v in conteo.items() if v > 0}
    if not conteo:
        return None

    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.size': 9,
        'axes.facecolor': 'white',
        'figure.facecolor': 'white',
        'axes.edgecolor': '#E2E8F0',
        'axes.grid': False,
        'grid.color': '#F1F5F9',
        'grid.alpha': 1,
        'xtick.color': '#64748B',
        'ytick.color': '#64748B',
        'text.color': '#1E293B',
    })

    fig = plt.figure(figsize=(12, 7))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.3], hspace=0.35, wspace=0.45)

    estados = list(conteo.keys())
    valores = list(conteo.values())
    colores = [COLORES[e] for e in estados]
    total = sum(valores)
    pcts = [v / total * 100 for v in valores]

    # === DONUT ===
    ax1 = fig.add_subplot(gs[0, 0])
    wedges, texts, autotexts = ax1.pie(
        valores, labels=None, autopct='%1.1f%%', startangle=90,
        colors=colores,
        wedgeprops={'width': 0.45, 'edgecolor': 'white', 'linewidth': 2.5},
        textprops={'fontsize': 8, 'color': 'white', 'fontweight': 'bold'},
        pctdistance=0.75,
    )
    for t in autotexts:
        t.set_fontsize(8)
        t.set_fontweight('bold')

    legend_labels = [f'{NOMBRES[e]}  {v}  ({p:.0f}%)' for e, v, p in zip(estados, valores, pcts)]
    ax1.legend(wedges, legend_labels, loc='center left', bbox_to_anchor=(1.25, 0.5),
               fontsize=7.5, frameon=False, handletextpad=1.2)

    circle = plt.Circle((0, 0), 0.28, fc='white', ec='#E2E8F0', linewidth=1)
    ax1.add_artist(circle)
    ax1.text(0, 0.08, f'{total}', ha='center', va='center', fontsize=18, fontweight='bold', color='#1E293B')
    ax1.text(0, -0.08, 'Total', ha='center', va='center', fontsize=7, color='#94A3B8')
    ax1.set_title('Distribución por Estado', fontsize=10, fontweight='bold', pad=10, color='#1E293B')

    # === BARRAS HORIZONTALES ===
    ax2 = fig.add_subplot(gs[0, 1])
    y_pos = np.arange(len(estados))
    bars = ax2.barh(y_pos, valores, height=0.5, color=colores, edgecolor='white', linewidth=1.5, zorder=3)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([NOMBRES[e] for e in estados], fontsize=8.5, color='#475569')
    ax2.tick_params(axis='y', length=0)
    ax2.tick_params(axis='x', length=3, colors='#94A3B8')

    max_val = max(valores)
    for i, (v, p) in enumerate(zip(valores, pcts)):
        ax2.text(v + max_val * 0.02, i, f'{v}  ({p:.0f}%)', va='center', fontsize=8.5,
                 fontweight='bold', color='#1E293B')

    ax2.set_xlim(0, max_val * 1.25)
    ax2.set_xlabel('Cantidad de Tickets', fontsize=8, color='#94A3B8', labelpad=8)
    ax2.set_title('Comparativa por Estado', fontsize=10, fontweight='bold', pad=10, color='#1E293B')
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['left'].set_visible(False)
    ax2.spines['bottom'].set_color('#E2E8F0')
    ax2.grid(axis='x', color='#F1F5F9', zorder=0)

    # === LÍNEA DE TIEMPO ===
    ax3 = fig.add_subplot(gs[1, :])
    tickets_con_fecha = tickets_filtrados.filter(fecha_creacion__isnull=False)

    if tickets_con_fecha.exists():
        tickets_raw = list(tickets_con_fecha.values('id', 'fecha_creacion', 'id_estado'))
        hoy = timezone.now().date()
        fecha_inicio = (hoy - timedelta(days=180)).replace(day=1)

        fechas = {}
        fecha_actual = fecha_inicio
        while fecha_actual <= hoy:
            key = fecha_actual.strftime('%Y-%m')
            fechas[key] = {
                'label': fecha_actual.strftime('%b %Y'),
                'abierto': 0, 'en_progreso': 0, 'cerrado': 0,
            }
            if fecha_actual.month == 12:
                fecha_actual = fecha_actual.replace(year=fecha_actual.year + 1, month=1)
            else:
                fecha_actual = fecha_actual.replace(month=fecha_actual.month + 1)

        for ticket in tickets_raw:
            fecha = ticket['fecha_creacion'].date()
            if fecha < fecha_inicio:
                continue
            key = fecha.strftime('%Y-%m')
            if key in fechas and ticket['id_estado'] in fechas[key]:
                fechas[key][ticket['id_estado']] += 1

        x_labels = [d['label'] for _, d in sorted(fechas.items())]

        for estado in ['abierto', 'en_progreso', 'cerrado']:
            vals = [fechas[k][estado] for k in sorted(fechas.keys())]
            ax3.plot(x_labels, vals, marker='o', linewidth=1.8, markersize=5,
                     label=NOMBRES[estado], color=COLORES[estado], zorder=3)

        totales = [sum(fechas[k][e] for e in ['abierto', 'en_progreso', 'cerrado']) for k in sorted(fechas.keys())]
        ax3.plot(x_labels, totales, marker='s', linewidth=2.5, markersize=6,
                 color='#1E293B', label='Total', zorder=4)

        for i, (x, y) in enumerate(zip(x_labels, totales)):
            ax3.annotate(str(y), (i, y), xytext=(0, 6),
                         textcoords='offset points', ha='center', fontsize=7.5, color='#1E293B', fontweight='bold')

        if len(totales) > 1:
            x_num = np.arange(len(totales))
            z = np.polyfit(x_num, totales, 1)
            p = np.poly1d(z)
            ax3.plot(x_labels, p(x_num), '--', linewidth=1.2, alpha=0.5, color='#94A3B8', label='Tendencia', zorder=1)

            if abs(z[0]) >= 0.1:
                direccion = 'creciente' if z[0] > 0 else 'decreciente'
                ax3.text(0.02, 0.97, f'Tendencia {direccion} ({abs(z[0]):.1f}/mes)',
                         transform=ax3.transAxes, fontsize=7.5, color='#64748B',
                         va='top', ha='left')

        ax3.set_xlabel('Mes', fontsize=8, color='#94A3B8', labelpad=8)
        ax3.set_ylabel('Tickets', fontsize=8, color='#94A3B8', labelpad=8)
        ax3.set_title('Evolución Mensual', fontsize=10, fontweight='bold', pad=10, color='#1E293B')
        ax3.spines['top'].set_visible(False)
        ax3.spines['right'].set_visible(False)
        ax3.spines['left'].set_color('#E2E8F0')
        ax3.spines['bottom'].set_color('#E2E8F0')
        ax3.tick_params(colors='#94A3B8', length=3)
        ax3.grid(axis='y', color='#F1F5F9', zorder=0)
        ax3.legend(loc='upper left', bbox_to_anchor=(1.02, 1), fontsize=7.5, frameon=False, labelcolor='#475569')
        plt.setp(ax3.get_xticklabels(), rotation=30, ha='right', fontsize=7.5)
    else:
        ax3.text(0.5, 0.5, 'Sin datos mensuales', ha='center', va='center', fontsize=11, color='#94A3B8')
        ax3.set_frame_on(False)
        ax3.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    fig.suptitle(titulo, fontsize=13, fontweight='bold', y=0.97, color='#1E293B')

    buf = io.BytesIO()
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig(buf, format='png', dpi=150)
    plt.close(fig)
    buf.seek(0)
    img = base64.b64encode(buf.getvalue()).decode('utf-8')
    buf.close()
    return f'data:image/png;base64,{img}'