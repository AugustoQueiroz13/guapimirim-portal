from django.db import migrations


def cadastrar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.update_or_create(
        slug='megamasterlounge',
        defaults={
            'nome': 'Mega Master Lounge',
            'categoria': 'RESTAURANTE',
            'especialidade': 'Jantar, drinks, pizzas e petiscos',
            'bairro': 'Centro',
            'endereco': 'Av. Dedo de Deus, 1200, Estação Cambucás, Guapimirim - RJ',
            'latitude': -22.5301490,
            'longitude': -42.9869450,
            'telefone': '(21) 97159-0393',
            'horario': 'Todos os dias 17h30 às 23h45',
            'delivery': True,
            'descricao': 'Lounge na Estação Cambucás para jantar e drinks, com pizzas, petiscos e eventos.',
            'instagram': 'https://www.instagram.com/megamaster.lounge',
            'link_cardapio': 'https://app.cardapioweb.com/megamasteresfihas',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0052_remove_una_caverna_cadastra_hummm')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
