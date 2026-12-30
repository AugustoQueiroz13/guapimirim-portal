from django.db import migrations


def renomear(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Comercio.objects.filter(slug='rede-economia-francis').update(nome='Rede Economia')
    Comercio.objects.filter(slug='drogarias-godoy-francis').update(nome='Drogarias Godoy')


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0033_principais_comercios'),
    ]

    operations = [
        migrations.RunPython(renomear, migrations.RunPython.noop),
    ]
