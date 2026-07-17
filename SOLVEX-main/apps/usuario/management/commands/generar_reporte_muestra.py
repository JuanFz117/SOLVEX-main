from django.core.management.base import BaseCommand
from django.template.loader import render_to_string
from django.utils import timezone
from django.db.models import ExpressionWrapper, F, DurationField, Avg, Count, Q
from weasyprint import HTML
from apps.tickets.models import Tickets, Ticket_prioridad, MotivoCierre, TipoSoporte

import os
from django.conf import settings
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import io
import base64
import logging

logger = logging.getLogger(__name__)

def logo_base64(nombre='SOLVEX_HD.png'):
    ruta = os.path.join(settings.BASE_DIR, 'static', 'images', nombre)
    if os.path.exists(ruta):
        with open(ruta, 'rb') as f:
            return f'data:image/png;base64,{base64.b64encode(f.read()).decode("utf-8")}'
    return None

COLORES = {
    'abierto': '#EF4444',
    'en_progreso': '#F59E0B',
    'cerrado': '#10B981',
}

NOMBRES = {
    'abierto': 'Abierto',
    'en_progreso': 'En Progreso',
    'cerrado': 'Cerrado',
}


def generar_grafico(tickets_filtrados, titulo='Dashboard de Tickets'):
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

    ax1 = fig.add_subplot(gs[0, 0])
    wedges, _, autotexts = ax1.pie(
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

    ax3 = fig.add_subplot(gs[1, :])
    tickets_con_fecha = tickets_filtrados.filter(fecha_creacion__isnull=False)
    if tickets_con_fecha.exists():
        tickets_raw = list(tickets_con_fecha.values('id', 'fecha_creacion', 'id_estado'))
        hoy = timezone.now().date()
        fecha_inicio_graf = (hoy - timezone.timedelta(days=180)).replace(day=1)
        fechas = {}
        fecha_actual = fecha_inicio_graf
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
            if fecha < fecha_inicio_graf:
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


class Command(BaseCommand):
    help = 'Genera un reporte PDF de muestra con el diseño mejorado'

    def add_arguments(self, parser):
        parser.add_argument('--output', type=str, default='/tmp/reporte_muestra.pdf',
                          help='Ruta del archivo PDF de salida')

    def handle(self, *args, **options):
        output_path = options['output']

        from apps.usuario.models import Usuario
        superadmin = Usuario.objects.filter(is_superuser=True).first()
        if not superadmin:
            self.stderr.write('No se encontró un superadmin')
            return

        tickets_base = Tickets.objects.all()
        reporte_data = {}
        fecha_hoy = timezone.now().date()

        # Conteo por estado
        reporte_data['conteo_estados'] = {
            'abierto': tickets_base.filter(id_estado='abierto').count(),
            'en_progreso': tickets_base.filter(id_estado='en_progreso').count(),
            'cerrado': tickets_base.filter(id_estado='cerrado').count(),
        }
        total_tickets = sum(reporte_data['conteo_estados'].values())
        reporte_data['total_tickets'] = total_tickets

        # Período
        primer_ticket = tickets_base.order_by('fecha_creacion').first()
        ultimo_ticket = tickets_base.order_by('-fecha_creacion').first()
        if primer_ticket and ultimo_ticket:
            fi = primer_ticket.fecha_creacion.date()
            fu = ultimo_ticket.fecha_creacion.date()
            reporte_data['periodo_descripcion'] = f"{fi.strftime('%d/%m/%Y')} — {fu.strftime('%d/%m/%Y')}"

        # Promedio solución
        tickets_cerrados = tickets_base.filter(id_estado='cerrado', fecha_cierre__isnull=False, fecha_creacion__isnull=False)
        diff = ExpressionWrapper(F('fecha_cierre') - F('fecha_creacion'), output_field=DurationField())
        prom = tickets_cerrados.annotate(tiempo_solucion=diff).aggregate(promedio=Avg('tiempo_solucion'))
        if prom['promedio']:
            total_seg = prom['promedio'].total_seconds()
            dias = int(total_seg // 86400)
            horas = int((total_seg % 86400) // 3600)
            if dias > 0:
                reporte_data['promedio_solucion'] = f"{dias}d {horas}h"
            else:
                reporte_data['promedio_solucion'] = f"{horas}h {int((total_seg % 3600) // 60)}m"

        # Tasa de cierre
        if total_tickets > 0:
            reporte_data['tasa_cierre'] = round(tickets_cerrados.count() / total_tickets * 100, 1)

        # Tickets sin asignar
        reporte_data['tickets_sin_asignar'] = tickets_base.filter(id_estado='abierto', asignado_a__isnull=True).count()

        # Tiempo asignación
        tickets_asignados = tickets_base.exclude(fecha_asignacion__isnull=True).exclude(fecha_creacion__isnull=True)
        diff_asig = ExpressionWrapper(F('fecha_asignacion') - F('fecha_creacion'), output_field=DurationField())
        prom_asig = tickets_asignados.annotate(tiempo_asignacion=diff_asig).aggregate(promedio=Avg('tiempo_asignacion'))
        if prom_asig['promedio']:
            seg = prom_asig['promedio'].total_seconds()
            if seg < 3600:
                reporte_data['promedio_asignacion'] = f"{int(seg // 60)} min"
            else:
                reporte_data['promedio_asignacion'] = f"{int(seg // 3600)}h {int((seg % 3600) // 60)}m"

        # Consolidado agencia
        reporte_data['consolidado_agencia'] = list(tickets_base.exclude(
            agencia_corresponsal__isnull=True
        ).exclude(
            agencia_corresponsal__nombre__iexact='No Aplica'
        ).values('agencia_corresponsal__nombre').annotate(
            count=Count('id')
        ).order_by('-count'))

        # Consolidado administrativa
        reporte_data['consolidado_administrativa'] = list(tickets_base.exclude(
            administrativa__isnull=True
        ).exclude(
            administrativa__nombre__iexact='No Aplica'
        ).values('administrativa__nombre').annotate(
            count=Count('id')
        ).order_by('-count'))

        # Motivos de cierre
        motivos_raw = tickets_cerrados.values('motivo_cierre').annotate(
            cantidad=Count('id')
        ).order_by('motivo_cierre')
        motivos_map = dict(MotivoCierre.todos.values_list('id', 'nombre'))
        total_cerrados = tickets_cerrados.count()
        reporte_data['conteo_todos_motivos'] = [
            {
                'motivo': motivos_map.get(item['motivo_cierre'], str(item['motivo_cierre'])),
                'cantidad': item['cantidad'],
                'porcentaje': round(item['cantidad'] / total_cerrados * 100, 1) if total_cerrados else 0
            }
            for item in motivos_raw if item['motivo_cierre']
        ]

        # Categorías
        raw_cat = tickets_base.values('tipo_soporte', 'tipo_soporte__nombre').annotate(
            cantidad=Count('id')
        ).order_by('tipo_soporte__nombre')
        reporte_data['conteo_todas_categorias'] = [
            {
                'nombre': item['tipo_soporte__nombre'] or f"ID {item['tipo_soporte']}",
                'cantidad': item['cantidad'],
                'porcentaje': round(item['cantidad'] / total_tickets * 100, 1) if total_tickets else 0,
            }
            for item in raw_cat
        ]

        # Prioridades
        if Ticket_prioridad.objects.exists():
            prio_data = tickets_base.values('id_prioridad', 'id_prioridad__nombre').annotate(
                cantidad=Count('id')
            ).order_by('-cantidad')
            reporte_data['conteo_prioridades'] = [
                {
                    'prioridad': p['id_prioridad__nombre'] or 'Sin prioridad',
                    'cantidad': p['cantidad'],
                    'porcentaje': round(p['cantidad'] / total_tickets * 100, 1) if total_tickets else 0
                }
                for p in prio_data if p['id_prioridad']
            ]

        # Por usuario
        user_data = tickets_base.values('usuario__username').annotate(
            cantidad=Count('id')
        ).order_by('-cantidad')
        reporte_data['conteo_por_usuario'] = [
            {
                'usuario': u['usuario__username'] or 'Sistema',
                'cantidad': u['cantidad'],
                'porcentaje': round(u['cantidad'] / total_tickets * 100, 1) if total_tickets else 0
            }
            for u in user_data[:15]
        ]

        # Gráfico
        grafico = generar_grafico(tickets_base)

        # Render PDF
        context = {
            'superadmin_user': superadmin,
            'fecha_hoy': fecha_hoy,
            'reporte_data': reporte_data,
            'grafico_mensual_b64': grafico,
            'logo_b64': logo_base64(),
            'titulo': 'Reporte General de Tickets',
        }

        html_string = render_to_string('superadmin/reporte_template.html', context)

        try:
            html = HTML(string=html_string)
            result = html.write_pdf()
            with open(output_path, 'wb') as f:
                f.write(result)
            self.stdout.write(self.style.SUCCESS(f'PDF generado: {output_path}'))
        except Exception as e:
            logger.error(f'Error al generar PDF: {e}', exc_info=True)
            self.stderr.write(f'Error: {e}')
