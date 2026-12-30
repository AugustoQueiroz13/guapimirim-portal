from django.db import migrations

def credito(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='capela-de-santana-do-bananal').update(credito_foto='Fotos: Viva Guapi')

class Migration(migrations.Migration):
    dependencies = [('api', '0044_historia_nossa_senhora_ajuda')]
    operations = [migrations.RunPython(credito, migrations.RunPython.noop)]
