from django.db import migrations


def cadastrar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.update_or_create(
        slug='sarduimperiodofogo',
        defaults={
            'nome': 'Sardu Império do Fogo',
            'categoria': 'RESTAURANTE',
            'especialidade': 'Steakhouse, burgers artesanais e American BBQ',
            'bairro': 'Centro',
            'endereco': 'Av. Dedo de Deus, 1200, Loja 12, Estação Cambucás, Guapimirim - RJ',
            'latitude': -22.5299530,
            'longitude': -42.9857780,
            'telefone': '(21) 98428-2215',
            'horario': 'Dom a qui 18h30 às 23h, sex e sáb 18h30 às 23h45',
            'delivery': True,
            'descricao': 'Steakhouse na Estação Cambucás especializada em burgers artesanais e American BBQ, com tábuas de churrasco e cortes na parrilla.',
            'instagram': 'https://www.instagram.com/sarduimperiodofogo',
            'link_cardapio': 'https://app.menudino.com/sardu',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0053_cadastra_mega_master_lounge')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
