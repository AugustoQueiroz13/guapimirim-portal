from django.db import migrations


def cadastrar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.update_or_create(
        slug='acaifavorito',
        defaults={
            'nome': 'Açaí Favorito',
            'categoria': 'SORVETERIA',
            'especialidade': 'Açaí no copo com frutas e acompanhamentos, delivery',
            'bairro': 'Jardim Guapimirim',
            'endereco': 'Rua Francisco Buarque, lote 34, quadra 85, Guapimirim - RJ',
            'latitude': -22.5591390,
            'longitude': -42.9909200,
            'telefone': '(21) 98239-8336',
            'horario': 'Seg a sex 15h às 22h, sáb e dom 13h às 22h',
            'delivery': True,
            'descricao': 'Açaí no copo montado na hora, com frutas e acompanhamentos, para retirar ou pedir pelo delivery.',
            'instagram': 'https://www.instagram.com/acai_favorito',
            'link_cardapio': 'https://instadelivery.com.br/acaifavorito',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0054_cadastra_sardu')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
