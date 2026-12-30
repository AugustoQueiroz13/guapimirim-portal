from django.db import migrations


def cadastrar(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Comercio.objects.update_or_create(
        slug='rede-carioca-parada-modelo',
        defaults={
            'nome': 'Rede Carioca', 'categoria': 'MERCADO', 'bairro': 'Parada Modelo',
            'endereco': 'Estrada Rio-Friburgo, 39, Parada Modelo, Guapimirim - RJ',
            'latitude': -22.547025, 'longitude': -42.986376, 'telefone': '(21) 99936-3369',
            'descricao': 'Supermercado com padaria em Parada Modelo, na Estrada Rio-Friburgo.',
            'horario_funcionamento': 'Domingo a sexta, 8h às 18h. Sábado, 8h às 21h.',
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0034_nomes_francis'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
