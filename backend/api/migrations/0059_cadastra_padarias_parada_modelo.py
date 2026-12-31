from django.db import migrations


def cadastrar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.update_or_create(
        slug='padariadoisirmaos',
        defaults={
            'nome': 'Padaria e Lanchonete Dois Irmãos',
            'categoria': 'CAFE E PADARIA',
            'especialidade': 'Padaria e lanchonete tradicional de Parada Modelo',
            'bairro': 'Parada Modelo',
            'endereco': 'Estrada Rio-Friburgo, 90, Parada Modelo, Guapimirim - RJ',
            'latitude': -22.5474280,
            'longitude': -42.9863520,
            'telefone': '(21) 2632-5280',
            'horario': 'Todos os dias, 6h às 22h',
            'descricao': 'Padaria e lanchonete na Estrada Rio-Friburgo, em Parada Modelo, para o café da manhã, o lanche da tarde e as encomendas do bairro.',
        },
    )
    Gastronomia.objects.update_or_create(
        slug='padariajoseana',
        defaults={
            'nome': 'Padaria e Confeitaria Joseana',
            'categoria': 'CAFE E PADARIA',
            'especialidade': 'Padaria e confeitaria tradicional, desde 1992',
            'bairro': 'Parada Modelo',
            'endereco': 'Estrada Rio-Friburgo, 250, Parada Modelo, Guapimirim - RJ',
            'latitude': -22.5477930,
            'longitude': -42.9852300,
            'telefone': '(21) 2632-4412',
            'horario': 'Todos os dias, 6h às 20h',
            'descricao': 'Padaria e confeitaria tradicional de Parada Modelo, na Estrada Rio-Friburgo, com pães, bolos e doces de produção própria.',
        },
    )
    Gastronomia.objects.update_or_create(
        slug='padariapaoeprosa',
        defaults={
            'nome': 'Padaria Pão e Prosa',
            'categoria': 'CAFE E PADARIA',
            'especialidade': 'Padaria e confeitaria no km 0 da Rio-Friburgo',
            'bairro': 'Parada Modelo',
            'endereco': 'Estrada Rio-Friburgo, 591, Loja 3, Parada Modelo, Guapimirim - RJ',
            'latitude': -22.5493160,
            'longitude': -42.9801470,
            'descricao': 'Padaria e confeitaria em Parada Modelo, no início da Estrada Rio-Friburgo, para o café e o lanche de quem mora ou passa pelo bairro.',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0058_paraiso_da_serra_coordenadas_cafe')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
