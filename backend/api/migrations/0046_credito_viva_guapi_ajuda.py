from django.db import migrations

def credito(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='igreja-nossa-senhora-da-ajuda').update(credito_foto='Fotos: Viva Guapi')

class Migration(migrations.Migration):
    dependencies = [('api', '0045_credito_viva_guapi_santana')]
    operations = [migrations.RunPython(credito, migrations.RunPython.noop)]
