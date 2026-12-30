from django.db import migrations


def cadastrar(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    dados = [
        ('drogaria-dubairro-vale', {
            'nome': 'Drogaria Dubairro Vale', 'categoria': 'FARMACIA', 'bairro': 'Vale das Pedrinhas',
            'endereco': 'Rua José Maria da Silva, 881, Vale das Pedrinhas, Guapimirim - RJ',
            'latitude': -22.655711, 'longitude': -42.993827, 'telefone': '(21) 97277-2705',
            'descricao': 'Farmácia na rua principal do Vale das Pedrinhas, com medicamentos, perfumaria e itens de cuidado pessoal para moradores do segundo distrito.',
            'horario_funcionamento': 'Segunda a sábado, 8h às 19h30. Domingo, 8h às 15h.',
        }),
        ('supermercado-novo-vale', {
            'nome': 'Supermercado Novo Vale', 'categoria': 'MERCADO', 'bairro': 'Vale das Pedrinhas',
            'endereco': 'Rua José Maria da Silva, 3923, Vale das Pedrinhas, Guapimirim - RJ',
            'latitude': -22.650134, 'longitude': -42.991328, 'telefone': '(21) 3630-1304',
            'descricao': 'Supermercado no Vale das Pedrinhas para as compras do dia a dia, com mercearia, bebidas, limpeza e produtos frescos.',
            'horario_funcionamento': 'Todos os dias, 7h às 19h.',
        }),
        ('mercado-do-haroldo', {
            'nome': 'Mercado do Haroldo', 'categoria': 'MERCADO', 'bairro': 'Vila Olímpia',
            'endereco': 'Avenida do Sol, 611, Vila Olímpia, Guapimirim - RJ',
            'latitude': -22.668113, 'longitude': -43.022947, 'telefone': '',
            'descricao': 'Mercado com padaria na Vila Olímpia, referência de compras do bairro para moradores e visitantes da região.',
            'horario_funcionamento': 'Segunda a sábado, 7h às 20h. Domingo, 7h às 13h.',
        }),
        ('mercado-da-bahiana', {
            'nome': 'Mercado da Bahiana', 'categoria': 'MERCADO', 'bairro': 'Vila Olímpia',
            'endereco': 'Rua 82, lote 1, quadra 210, Vila Olímpia, Guapimirim - RJ',
            'latitude': -22.662040, 'longitude': -43.003806, 'telefone': '(21) 98207-9704',
            'instagram': 'https://www.instagram.com/mercadodabahiana',
            'descricao': 'Mercado na Vila Olímpia aberto todos os dias até as 22h, com mercearia completa para as compras da família.',
            'horario_funcionamento': 'Todos os dias, 7h às 22h.',
        }),
    ]
    for slug, campos in dados:
        Comercio.objects.update_or_create(slug=slug, defaults=campos)


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0030_pantanal_botos'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
