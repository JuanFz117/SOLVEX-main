from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('tickets', '0007_motivocierre_activo_tickets_activo_and_more'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='tickets',
            name='activo',
        ),
    ]
