# Plantillas SendGrid - SOLVEX HelpDesk

## 1. Ticket Creado

**ID:** `d-731dbf62bb4b475ea11c52c571fb0f31`  
**Variable settings:** `SENDGRID_CREATED_TEMPLATE_ID`  
**Para:** Administradores de la categoría  
**Asunto sugerido:** `Nuevo Ticket #{{ticket_id}} - {{motivo}}`

### Variables

| Variable | Descripción |
|---|---|
| `{{ticket_id}}` | Número del ticket |
| `{{motivo}}` | Asunto/motivo del ticket |
| `{{detalle}}` | Descripción completa |
| `{{tipo_soporte}}` | Tipo de soporte |
| `{{prioridad}}` | Prioridad (Alta/Media/Baja) |
| `{{usuario_nombre}}` | Nombre del colaborador |
| `{{usuario_email}}` | Email del colaborador |
| `{{fecha_creacion}}` | Fecha y hora de creación |
| `{{ticket_url}}` | Link al detalle |

### HTML

```html
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"></head>
<body style="font-family: Arial, sans-serif; background: #f4f6f9; padding: 20px;">
  <table width="100%" style="max-width: 600px; margin: auto; background: white; border-radius: 8px; overflow: hidden;">
    <tr><td style="background: #2563eb; padding: 20px; text-align: center;">
      <h1 style="color: white; margin: 0;">Nuevo Ticket #{{ticket_id}}</h1>
    </td></tr>
    <tr><td style="padding: 30px;">
      <p><strong>Motivo:</strong> {{motivo}}</p>
      <p><strong>Descripción:</strong> {{detalle}}</p>
      <p><strong>Tipo de Soporte:</strong> {{tipo_soporte}}</p>
      <p><strong>Prioridad:</strong> {{prioridad}}</p>
      <p><strong>Creado por:</strong> {{usuario_nombre}} ({{usuario_email}})</p>
      <p><strong>Fecha:</strong> {{fecha_creacion}}</p>
      <div style="text-align: center; margin-top: 30px;">
        <a href="{{ticket_url}}" style="background: #2563eb; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px;">Ver Ticket</a>
      </div>
    </td></tr>
  </table>
</body>
</html>
```

---

## 2. Ticket Actualizado

**ID:** `SENDGRID_UPDATED_TEMPLATE_ID`  
**Para:** Colaborador que creó el ticket  
**Asunto sugerido:** `Respuesta en tu Ticket #{{ticket_id}} - {{motivo}}`

### Variables

| Variable | Descripción |
|---|---|
| `{{ticket_id}}` | Número del ticket |
| `{{motivo}}` | Asunto/motivo del ticket |
| `{{detalle}}` | Descripción del caso |
| `{{admin_nombre}}` | Nombre del administrador que respondió |
| `{{comentario}}` | Texto de la respuesta |
| `{{tipo_soporte}}` | Tipo de soporte |
| `{{fecha_actualizacion}}` | Fecha y hora de la respuesta |
| `{{ticket_url}}` | Link al detalle |

### HTML

```html
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"></head>
<body style="font-family: Arial, sans-serif; background: #f4f6f9; padding: 20px;">
  <table width="100%" style="max-width: 600px; margin: auto; background: white; border-radius: 8px; overflow: hidden;">
    <tr><td style="background: #ca8a04; padding: 20px; text-align: center;">
      <h1 style="color: white; margin: 0;">Ticket #{{ticket_id}} Actualizado</h1>
    </td></tr>
    <tr><td style="padding: 30px;">
      <p><strong>Motivo:</strong> {{motivo}}</p>
      <p><strong>Tipo de Soporte:</strong> {{tipo_soporte}}</p>

      <h3 style="color: #475569; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px;">Descripción del Caso</h3>
      <div style="background: #f8fafc; padding: 15px; border-radius: 6px; border-left: 4px solid #94a3b8; margin-bottom: 20px;">
        {{detalle}}
      </div>

      <h3 style="color: #475569; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px;">Respuesta del Administrador</h3>
      <p><strong>Atendido por:</strong> {{admin_nombre}}</p>
      <div style="background: #f0fdf4; padding: 15px; border-radius: 6px; border-left: 4px solid #22c55e; margin-bottom: 15px;">
        {{comentario}}
      </div>
      <p><strong>Fecha:</strong> {{fecha_actualizacion}}</p>
      <div style="text-align: center; margin-top: 30px;">
        <a href="{{ticket_url}}" style="background: #ca8a04; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px;">Ver Ticket</a>
      </div>
    </td></tr>
  </table>
</body>
</html>
```

---

## 3. Ticket Cerrado

**ID:** `d-42a939635f074fc9a1d8de1c56db2c36`  
**Variable settings:** `SENDGRID_CLOSED_TEMPLATE_ID`  
**Para:** Colaborador que creó el ticket  
**Asunto sugerido:** `Ticket #{{ticket_id}} Cerrado - {{motivo}}`

### Variables

| Variable | Descripción |
|---|---|
| `{{ticket_id}}` | Número del ticket |
| `{{motivo}}` | Asunto/motivo del ticket |
| `{{motivo_cierre}}` | Razón de cierre |
| `{{comentario_cierre}}` | Comentario adicional del admin |
| `{{admin_nombre}}` | Nombre del admin que cerró |
| `{{fecha_cierre}}` | Fecha y hora de cierre |
| `{{ticket_url}}` | Link al detalle |

### HTML

```html
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"></head>
<body style="font-family: Arial, sans-serif; background: #f4f6f9; padding: 20px;">
  <table width="100%" style="max-width: 600px; margin: auto; background: white; border-radius: 8px; overflow: hidden;">
    <tr><td style="background: #16a34a; padding: 20px; text-align: center;">
      <h1 style="color: white; margin: 0;">Ticket #{{ticket_id}} Cerrado</h1>
    </td></tr>
    <tr><td style="padding: 30px;">
      <p><strong>Motivo:</strong> {{motivo}}</p>
      <p><strong>Cerrado por:</strong> {{admin_nombre}}</p>
      <p><strong>Motivo de cierre:</strong> {{motivo_cierre}}</p>
      {{#if comentario_cierre}}
      <p><strong>Comentario:</strong></p>
      <div style="background: #fef2f2; padding: 15px; border-radius: 6px; border-left: 4px solid #dc2626;">
        {{comentario_cierre}}
      </div>
      {{/if}}
      <p><strong>Fecha de cierre:</strong> {{fecha_cierre}}</p>
      <div style="text-align: center; margin-top: 30px;">
        <a href="{{ticket_url}}" style="background: #16a34a; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px;">Ver Detalle</a>
      </div>
    </td></tr>
  </table>
</body>
</html>
```

---

## 4. Actualización / Reasignación / Asignación (Template Único)

**ID:** `d-0ef81ff043e844028e155ed839b5359f`  
**Variable settings:** `SENDGRID_UPDATE_TEMPLATE_ID`  
**Uso:** Misma plantilla para 3 eventos, usa condicionales Handlebars  

### Variables

| Variable | Descripción |
|---|---|
| `{{ticket_id}}` | Número del ticket |
| `{{motivo}}` | Asunto/motivo del ticket |
| `{{detalle}}` | Descripción del caso |
| `{{admin_nombre}}` | Nombre del admin |
| `{{comentario}}` | Texto del comentario/respuesta |
| `{{soporte_anterior}}` | Tipo de soporte anterior (solo reasignación) |
| `{{soporte_nuevo}}` | Nuevo tipo de soporte (solo reasignación) |
| `{{fecha_actualizacion}}` | Fecha del evento |
| `{{ticket_url}}` | Link al detalle |
| `{{es_tomado}}` | `true` cuando admin toma el ticket |
| `{{es_reasignacion}}` | `true` cuando se reasigna |
| `{{es_mensaje}}` | `true` cuando admin responde |


PLatillas correo actualizacion, reasignacion y asignacion

<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="font-family: Arial, sans-serif; background-color: #f4f6f9; padding: 20px; margin: 0; -webkit-font-smoothing: antialiased;">
  <table width="100%" border="0" cellpadding="0" cellspacing="0" style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; overflow: hidden; border-collapse: collapse; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
    
    <tr>
      <td style="padding: 25px; text-align: center; background-color: #ffffff; border-bottom: 5px solid #ca8a04;">
        <img src="http://cdn.mcauto-images-production.sendgrid.net/184199accc88acbc/1a45d760-0acd-4ae2-aa8c-4e92b2af8edc/1500x300.png" alt="SOLVEX" style="max-width: 250px; height: auto; border: 0; display: block; margin: 0 auto;">
      </td>
    </tr>

    <tr>
      <td style="padding: 30px 30px 10px 30px; text-align: center;">
        <h1 style="color: #ca8a04; margin: 0; font-size: 22px; font-weight: bold;">
          {{#if es_tomado}}Tu Ticket #{{ticket_id}} ha sido asignado{{/if}}
          {{#if es_reasignacion}}Ticket #{{ticket_id}} Reasignado{{/if}}
          {{#if es_mensaje}}Nueva respuesta en Ticket #{{ticket_id}}{{/if}}
        </h1>
      </td>
    </tr>

    <tr>
      <td style="padding: 20px 30px 30px 30px; color: #333333; font-size: 15px; line-height: 1.6;">
        
        <p style="margin-top: 0; margin-bottom: 20px;"><strong style="color: #1e293b;">Motivo:</strong> {{motivo}}</p>

        {{#if es_tomado}}
        <div style="background-color: #fefce8; padding: 16px; border-radius: 6px; border-left: 4px solid #eab308; margin-bottom: 25px; color: #1f2937;">
          <p style="margin: 0;">🎉 ¡Buenas noticias! El administrador <strong>{{admin_nombre}}</strong> ha tomado tu caso y ya está trabajando en una solución.</p>
        </div>
        {{/if}}

        {{#if es_reasignacion}}
        <div style="background-color: #f8fafc; padding: 16px; border-radius: 6px; border-left: 4px solid #ca8a04; margin-bottom: 25px; color: #1f2937;">
          <p style="margin: 0 0 8px 0;">El ticket ha sido transferido de área para darte una mejor atención:</p>
          <p style="margin: 0 0 4px 0;"><strong>De:</strong> {{soporte_anterior}}</p>
          <p style="margin: 0 0 12px 0;"><strong>Para:</strong> <span style="color: #ca8a04; font-weight: bold;">{{soporte_nuevo}}</span></p>
          {{#if comentario}}
            <p style="margin: 0 0 4px 0; font-size: 14px; color: #475569;"><strong>Nota de reasignación:</strong></p>
            <p style="margin: 0; font-style: italic; color: #64748b;">"{{comentario}}"</p>
          {{/if}}
        </div>
        {{/if}}

        {{#if es_mensaje}}
        <h3 style="color: #475569; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px; font-size: 16px; margin-top: 0;">Respuesta del Administrador</h3>
        <p style="margin-top: 0; margin-bottom: 8px;"><strong style="color: #1e293b;">Atendido por:</strong> {{admin_nombre}}</p>
        <div style="background-color: #f0fdf4; padding: 16px; border-radius: 6px; border-left: 4px solid #22c55e; margin-bottom: 25px; color: #1f2937;">
          {{comentario}}
        </div>
        {{/if}}

        <p style="margin-top: 0; margin-bottom: 25px;"><strong style="color: #1e293b;">Última actualización:</strong> {{fecha_actualizacion}}</p>

        <h3 style="color: #475569; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px; font-size: 16px;">Descripción del Caso</h3>
        <div style="background-color: #f8fafc; padding: 16px; border-radius: 6px; border-left: 4px solid #94a3b8; margin-bottom: 25px; color: #1f2937;">
          {{detalle}}
        </div>
        
        <table width="100%" border="0" cellpadding="0" cellspacing="0">
          <tr>
            <td align="center" style="padding-top: 10px;">
              <a href="{{ticket_url}}" target="_blank" style="background-color: #ca8a04; color: #ffffff; padding: 12px 28px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Ver Chat de Soporte</a>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <tr>
      <td style="background-color: #f8fafc; padding: 25px; text-align: center; border-top: 1px solid #e2e8f0;">
        <p style="margin: 0; font-size: 13px; color: #64748b;">Desarrollado por Gerencia TI - 2026</p>
      </td>
    </tr>
  </table>
  <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; color: #888; font-size: 12px; text-align: center;">
    <p>Este es un mensaje automático del sistema de SOLVEX.</p>
    <p>Por favor, no respondas a este correo directamente.</p>
  </div>
</body>
</html>

Plantillas crear ticket

<!DOCTYPE html>

<html>

<head>

  <meta charset="utf-8">

  <meta name="viewport" content="width=device-width, initial-scale=1.0">

</head>

<body style="font-family: Arial, sans-serif; background-color: #f4f6f9; padding: 20px; margin: 0; -webkit-font-smoothing: antialiased;">

  <table width="100%" border="0" cellpadding="0" cellspacing="0" style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; overflow: hidden; border-collapse: collapse; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">

    

    <!-- Cabecera con Banner -->

    <tr>

      <td style="padding: 25px; text-align: center; background-color: #ffffff; border-bottom: 5px solid #2563eb;">

        <img src="http://cdn.mcauto-images-production.sendgrid.net/184199accc88acbc/1a45d760-0acd-4ae2-aa8c-4e92b2af8edc/1500x300.png" alt="SOLVEX" style="max-width: 250px; height: auto; border: 0; display: block; margin: 0 auto;">

      </td>

    </tr>



    <!-- Título del Ticket -->

    <tr>

      <td style="padding: 30px 30px 10px 30px; text-align: center;">

        <h1 style="color: #2563eb; margin: 0; font-size: 22px; font-weight: bold;">Nuevo Ticket #{{ticket_id}}</h1>

      </td>

    </tr>



    <!-- Contenido Principal -->

    <tr>

      <td style="padding: 20px 30px 30px 30px; color: #333333; font-size: 15px; line-height: 1.6;">

        

        <!-- Metadatos de lectura rápida -->

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Motivo:</strong> {{motivo}}</p>

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Tipo de Soporte:</strong> {{tipo_soporte}}</p>

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Prioridad:</strong> <span style="font-weight: bold; color: #dc2626;">{{prioridad}}</span></p>

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Creado por:</strong> {{usuario_nombre}}</p>

        <p style="margin-top: 0; margin-bottom: 25px;"><strong style="color: #1e293b;">Fecha:</strong> {{fecha_creacion}}</p>

        

        <!-- Descripción bloque largo al final -->

        <h3 style="color: #475569; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px; font-size: 16px; margin-top: 0;">Descripción</h3>

        <div style="background-color: #f8fafc; padding: 16px; border-radius: 6px; border-left: 4px solid #2563eb; margin-bottom: 25px; color: #1f2937;">

          {{detalle}}

        </div>

        

        <!-- Botón de acción -->

        <table width="100%" border="0" cellpadding="0" cellspacing="0">

          <tr>

            <td align="center" style="padding-top: 10px;">

              <a href="{{ticket_url}}" target="_blank" style="background-color: #2563eb; color: #ffffff; padding: 12px 28px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Ver Ticket</a>

            </td>

          </tr>

        </table>

      </td>

    </tr>



    <!-- Footer con Logo Cuadrado -->

    <tr>

      <td style="background-color: #f8fafc; padding: 25px; text-align: center; border-top: 1px solid #e2e8f0;">

        <p style="margin: 0; font-size: 13px; color: #64748b;">Desarrollado por Gerencia TI - 2026</p>

      </td>

    </tr>

  </table>

   <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; color: #888; font-size: 12px; text-align: center;">

    <p>Este es un mensaje automático del sistema de SOLVEX.</p>

    <p>Por favor, no respondas a este correo directamente.</p>

  </div>

</body>

</html> 



Platilla cerrar ticket

<html>

<head>

  <meta charset="utf-8">

  <meta name="viewport" content="width=device-width, initial-scale=1.0">

</head>

<body style="font-family: Arial, sans-serif; background-color: #f4f6f9; padding: 20px; margin: 0; -webkit-font-smoothing: antialiased;">

  <table width="100%" border="0" cellpadding="0" cellspacing="0" style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; overflow: hidden; border-collapse: collapse; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">

    <tr>

      <td style="padding: 25px; text-align: center; background-color: #ffffff; border-bottom: 5px solid #16a34a;">

        <img src="http://cdn.mcauto-images-production.sendgrid.net/184199accc88acbc/1a45d760-0acd-4ae2-aa8c-4e92b2af8edc/1500x300.png" alt="SOLVEX" style="max-width: 250px; height: auto; border: 0; display: block; margin: 0 auto;">

      </td>

    </tr>

    <tr>

      <td style="padding: 30px 30px 10px 30px; text-align: center;">

        <h1 style="color: #16a34a; margin: 0; font-size: 22px; font-weight: bold;">Ticket #{{ticket_id}} Cerrado</h1>

      </td>

    </tr>

    <tr>

      <td style="padding: 20px 30px 30px 30px; color: #333333; font-size: 15px; line-height: 1.6;">

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Motivo:</strong> {{motivo}}</p>

        <p style="margin-top: 0; margin-bottom: 12px;"><strong style="color: #1e293b;">Cerrado por:</strong> {{admin_nombre}}</p>

        <p style="margin-top: 0; margin-bottom: 15px;"><strong style="color: #1e293b;">Motivo de cierre:</strong> {{motivo_cierre}}</p>

        

        {{#if comentario_cierre}}

        <p style="margin-top: 0; margin-bottom: 8px;"><strong style="color: #1e293b;">Comentario adicional:</strong></p>

        <div style="background-color: #f0fdf4; padding: 16px; border-radius: 6px; border-left: 4px solid #22c55e; margin-bottom: 20px; color: #1f2937;">

          {{comentario_cierre}}

        </div>

        {{/if}}

        

        <p style="margin-top: 0; margin-bottom: 25px;"><strong style="color: #1e293b;">Fecha de cierre:</strong> {{fecha_cierre}}</p>

        

        <table width="100%" border="0" cellpadding="0" cellspacing="0">

          <tr>

            <td align="center" style="padding-top: 10px;">

              <a href="{{ticket_url}}" target="_blank" style="background-color: #16a34a; color: #ffffff; padding: 12px 28px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Ver Detalle</a>

            </td>

          </tr>

        </table>

      </td>

    </tr>

    <tr>

      <td style="background-color: #f8fafc; padding: 25px; text-align: center; border-top: 1px solid #e2e8f0;">

        <p style="margin: 0; font-size: 13px; color: #64748b;">Desarrollado por Gerencia TI - 2026</p>

      </td>

    </tr>

  </table>

    <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; color: #888; font-size: 12px; text-align: center;">

    <p>Este es un mensaje automático del sistema de SOLVEX.</p>

    <p>Por favor, no respondas a este correo directamente.</p>

  </div>

</body>

</html> 