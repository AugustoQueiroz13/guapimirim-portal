from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='poco-dos-homens').update(
        alerta_seguranca='Cuidado com pedras escorregadias e evite o banho em dia de chuva forte na serra, pelo risco de cabeça d\'água.'
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0025_corrige_homens_mocas'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
