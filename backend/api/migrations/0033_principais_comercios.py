from django.db import migrations


def cadastrar(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    # Rio Sul cadastrado e o de Parada Modelo; Centro e outra loja
    Comercio.objects.filter(nome='Rio Sul Supermercados').update(
        bairro='Parada Modelo',
        descricao='Supermercado em Parada Modelo.',
        instagram=None,
    )
    dados = [
        ('rio-sul-centro', {
            'nome': 'Rio Sul Supermercados Centro', 'categoria': 'MERCADO', 'bairro': 'Centro',
            'endereco': 'Avenida Dedo de Deus, 347, Centro, Guapimirim - RJ',
            'latitude': -22.524272, 'longitude': -42.980927, 'telefone': '',
            'instagram': 'https://www.instagram.com/riosulguapi',
            'descricao': 'Supermercado na Avenida Dedo de Deus, Centro.',
            'horario_funcionamento': 'Segunda a sábado, 7h às 21h30. Domingo, 7h às 17h.',
        }),
        ('francis-center', {
            'nome': 'Francis Center', 'categoria': 'VARIEDADES', 'bairro': 'Centro',
            'endereco': 'Avenida Dedo de Deus, 1500, Guapimirim - RJ',
            'latitude': -22.531644, 'longitude': -42.989376, 'telefone': '(21) 99224-7667',
            'instagram': 'https://www.instagram.com/franciscenterguapi',
            'descricao': 'Centro comercial com mercado, farmácia, academia e lojas.',
            'horario_funcionamento': 'Todos os dias, 6h às 23h.',
        }),
        ('rede-economia-francis', {
            'nome': 'Rede Economia Francis Center', 'categoria': 'MERCADO', 'bairro': 'Centro',
            'endereco': 'Avenida Dedo de Deus, 1500, Francis Center, Guapimirim - RJ',
            'latitude': -22.531644, 'longitude': -42.989376, 'telefone': '(21) 99224-7667',
            'instagram': 'https://www.instagram.com/franciscenterguapi',
            'descricao': 'Supermercado dentro do Francis Center.',
            'horario_funcionamento': 'Todos os dias, 6h às 23h.',
        }),
        ('drogarias-godoy-francis', {
            'nome': 'Drogarias Godoy Francis Center', 'categoria': 'FARMACIA', 'bairro': 'Centro',
            'endereco': 'Avenida Dedo de Deus, 1500, Francis Center, Guapimirim - RJ',
            'latitude': -22.531644, 'longitude': -42.989376, 'telefone': '',
            'descricao': 'Farmácia dentro do Francis Center, com delivery.',
        }),
        ('cityfarma-centro', {
            'nome': 'Cityfarma Centro', 'categoria': 'FARMACIA', 'bairro': 'Centro',
            'endereco': 'Avenida Dedo de Deus, 230, lojas 1 a 3, Centro, Guapimirim - RJ',
            'latitude': -22.523146, 'longitude': -42.980430, 'telefone': '(21) 3633-2000',
            'instagram': 'https://www.instagram.com/cityfarmaparadamodeloeguapi',
            'descricao': 'Farmácia na Avenida Dedo de Deus, Centro.',
            'horario_funcionamento': 'Segunda a sábado, 8h às 21h. Domingo, 8h às 14h.',
        }),
        ('cityfarma-parada-modelo', {
            'nome': 'Cityfarma Parada Modelo', 'categoria': 'FARMACIA', 'bairro': 'Parada Modelo',
            'endereco': 'Estrada Rio-Friburgo, 209, Parada Modelo, Guapimirim - RJ',
            'latitude': -22.547372, 'longitude': -42.985465, 'telefone': '(21) 3633-8433',
            'instagram': 'https://www.instagram.com/cityfarmaparadamodeloeguapi',
            'descricao': 'Farmácia em Parada Modelo, aberta até as 22h.',
            'horario_funcionamento': 'Segunda a sábado, 8h às 22h. Domingo, 8h às 18h.',
        }),
        ('mercado-isadu', {
            'nome': 'Mercado Isadu', 'categoria': 'MERCADO', 'bairro': 'Iconha',
            'endereco': 'Estrada da Caneca Fina, 499, Iconha, Guapimirim - RJ',
            'latitude': -22.513923, 'longitude': -42.968900, 'telefone': '(21) 2632-6979',
            'descricao': 'Mercado com padaria na Estrada da Caneca Fina, Iconha.',
            'horario_funcionamento': 'Segunda a sábado, 8h às 20h.',
        }),
    ]
    for slug, campos in dados:
        Comercio.objects.update_or_create(slug=slug, defaults=campos)


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0032_revisao_comercio'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
