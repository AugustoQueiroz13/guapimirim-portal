from django.db import migrations


def corrigir(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Gastronomia = apps.get_model('api', 'Gastronomia')
    # Rio Sul de Parada Modelo e o do Centro sao lojas diferentes.
    Comercio.objects.filter(slug='riosulsupermercados').update(
        bairro='Parada Modelo',
        endereco='Rodovia Rio-Friburgo, 247, Parada Modelo, Guapimirim - RJ',
        telefone='(21) 2632-4307',
        latitude=-22.5491300,
        longitude=-42.9806000,
    )
    # Vikings Sorveteria fechou.
    Gastronomia.objects.filter(slug='vikingssorveteria').delete()


class Migration(migrations.Migration):
    dependencies = [('api', '0049_categoria_capelas')]
    operations = [migrations.RunPython(corrigir, migrations.RunPython.noop)]
