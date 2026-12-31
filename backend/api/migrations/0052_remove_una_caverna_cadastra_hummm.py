from django.db import migrations


def ajustar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.filter(slug__in=['unapizza', 'cavernadodragao']).delete()
    Gastronomia.objects.update_or_create(
        slug='hummmpizzas',
        defaults={
            'nome': 'Hummm! Pizzas',
            'categoria': 'PIZZARIA',
            'especialidade': 'Pizzas salgadas e doces, pizza Mega de 70 cm',
            'bairro': 'Centro',
            'endereco': 'Rua Alcindo Guanabara, 10, Centro, Guapimirim - RJ',
            'latitude': -22.5190000,
            'longitude': -42.9785000,
            'telefone': '(21) 98579-3111',
            'horario': 'Todos os dias a partir das 18h',
            'delivery': True,
            'descricao': 'Pizzaria no Centro com salão amplo, área kids e a pizza Mega de 70 cm, que leva até quatro sabores.',
            'instagram': 'https://www.instagram.com/hummmpizzas.guapimirim',
            'link_cardapio': 'https://deliverydireto.com.br/hummmpizzas/guapimirim?dd=menu',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0051_pao_do_dia_e_padaria_praca_niteroi')]
    operations = [migrations.RunPython(ajustar, migrations.RunPython.noop)]
