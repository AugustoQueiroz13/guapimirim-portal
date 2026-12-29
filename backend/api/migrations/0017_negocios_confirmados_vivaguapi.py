from django.db import migrations


GASTRONOMIA = [
    {
        'nome': 'Recanto do Sabor',
        'slug': 'recantodosabor',
        'categoria': 'RESTAURANTE',
        'especialidade': 'Comida caseira, self-service no almoço',
        'bairro': 'Jardim Guapimirim',
        'endereco': 'Matriz no Jardim Guapimirim e filial na Av. Dedo de Deus',
        'telefone': '(21) 97068-9497',
        'horario': 'Todos os dias, 11h às 16h',
        'instagram': '@recantodosabor_guapi',
        'descricao': 'Restaurante de comida caseira com self-service no almoço, em duas unidades na cidade. Boa parada para almoçar antes ou depois das cachoeiras.',
    },
    {
        'nome': 'Cantinho do Sabor',
        'slug': 'cantinhodosabor',
        'categoria': 'RESTAURANTE',
        'especialidade': 'Comida caseira, self-service por quilo e prato comercial',
        'bairro': 'Centro',
        'endereco': 'Av. Dedo de Deus, 210, loja 3',
        'latitude': -22.522787,
        'longitude': -42.979960,
        'telefone': '(21) 2632-2021',
        'horario': 'Todos os dias, 11h às 16h',
        'instagram': '@cantinhodosaborguapi',
        'descricao': 'Almoço caseiro no Centro, com buffet variado, feijoada e bobó de camarão entre os destaques da casa.',
    },
    {
        'nome': 'Cervejaria Nossa Fábrica',
        'slug': 'cervejarianossafabrica',
        'categoria': 'CERVEJARIA',
        'especialidade': 'Cerveja artesanal e Beer Tour com visitação',
        'bairro': 'Centro',
        'endereco': 'Rua Fiscal Nereu Corrêa Vivas Filho',
        'latitude': -22.526697,
        'longitude': -42.969518,
        'telefone': '(21) 97306-1704',
        'horario': 'Visitação agendada, Beer Tour',
        'descricao': 'Uma das fábricas que colocaram Guapimirim na rota cervejeira da Região Verde Imperial. Recebe visitantes para conhecer a produção e degustar.',
    },
    {
        'nome': 'Joel Lanches',
        'slug': 'joellanches',
        'categoria': 'LANCHONETE',
        'especialidade': 'Lanches e pastelaria',
        'bairro': 'Parada Modelo',
        'endereco': 'Rua Genecy Martins Braga, 1491',
        'latitude': -22.548812,
        'longitude': -42.981498,
        'telefone': '',
        'horario': 'Todos os dias, 8h às 22h',
        'descricao': 'Lanchonete e pastelaria na Parada Modelo, parada prática para quem chega de trem ou está de passagem pelo bairro.',
    },
]

HOSPEDAGEM = [
    {
        'nome': 'Sítio Pousada Nosso Horizonte',
        'slug': 'sitiopousadanossohorizonte',
        'tipo': 'POUSADA',
        'descricao': 'Pousada de sítio no Jardim Anápolis, com espaço para eventos. Confirme estrutura e condições atuais antes de reservar.',
        'bairro': 'Jardim Anápolis',
        'endereco': 'Rua Vera Lucia Trindade, 214 a 254',
        'telefone': '',
        'cafe_da_manha': False,
    },
]


def cadastrar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Hospedagem = apps.get_model('api', 'Hospedagem')
    for dados in GASTRONOMIA:
        Gastronomia.objects.get_or_create(slug=dados['slug'], defaults=dados)
    for dados in HOSPEDAGEM:
        Hospedagem.objects.get_or_create(slug=dados['slug'], defaults=dados)


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0016_coordenadas_estabelecimentos'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
