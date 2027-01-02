from django.db import migrations


def creditar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='portais-de-hercules').update(
        credito_foto='Fotos: Chico Trekking'
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0068_portais_de_hercules')]
    operations = [migrations.RunPython(creditar, migrations.RunPython.noop)]
