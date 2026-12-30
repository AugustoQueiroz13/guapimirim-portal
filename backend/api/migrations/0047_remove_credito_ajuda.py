from django.db import migrations

def remover(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='igreja-nossa-senhora-da-ajuda').update(credito_foto='')

class Migration(migrations.Migration):
    dependencies = [('api', '0046_credito_viva_guapi_ajuda')]
    operations = [migrations.RunPython(remover, migrations.RunPython.noop)]
