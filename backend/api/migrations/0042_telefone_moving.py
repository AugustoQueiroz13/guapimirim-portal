from django.db import migrations

def corrigir(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Comercio.objects.filter(slug='academia-moving').update(telefone='(21) 96016-5331')

class Migration(migrations.Migration):
    dependencies = [('api', '0041_categoria_academia')]
    operations = [migrations.RunPython(corrigir, migrations.RunPython.noop)]
