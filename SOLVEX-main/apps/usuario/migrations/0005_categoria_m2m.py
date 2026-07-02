from django.db import migrations, models


def migrar_categorias_a_m2m(apps, schema_editor):
    """
    Migra los datos del campo CharField 'categoria' a la nueva
    tabla ManyToManyField 'categoria' (TipoSoporte).
    """
    Usuario = apps.get_model('usuario', 'Usuario')
    TipoSoporte = apps.get_model('tickets', 'TipoSoporte')

    CAT_MAP = {
        'Soporte Técnico': 'Soporte Técnico',
        'Soporte Operativo': 'Soporte Operativo',
        'Área de Desarrollo': 'Área de Desarrollo',
    }

    for user in Usuario.objects.all():
        old_cat = getattr(user, 'categoria', None)
        if old_cat and old_cat in CAT_MAP:
            try:
                tipo = TipoSoporte.objects.get(nombre=old_cat)
                user.categorias_m2m.add(tipo)
            except TipoSoporte.DoesNotExist:
                pass


class Migration(migrations.Migration):

    dependencies = [
        ('usuario', '0004_alter_usuario_categoria'),
        ('tickets', '0008_remove_tickets_activo'),
    ]

    operations = [
        migrations.AddField(
            model_name='usuario',
            name='categorias_m2m',
            field=models.ManyToManyField(
                blank=True,
                to='tickets.TipoSoporte',
                verbose_name='Categorías de Soporte'
            ),
        ),
        migrations.RunPython(
            migrar_categorias_a_m2m,
            reverse_code=migrations.RunPython.noop,
        ),
        migrations.RemoveField(
            model_name='usuario',
            name='categoria',
        ),
        migrations.RenameField(
            model_name='usuario',
            old_name='categorias_m2m',
            new_name='categoria',
        ),
    ]
