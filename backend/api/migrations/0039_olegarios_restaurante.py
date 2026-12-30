from django.db import migrations

def criar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.update_or_create(
        slug='olegarios-restaurante',
        defaults=dict(
            nome="Olegário's Restaurante",
            categoria='RESTAURANTE',
            especialidade='Buffet de almoço variado, com grelhados, saladas, sobremesas e opções japonesas',
            bairro='Centro',
            endereco='Rua Professor Rocha Faria, 245, Centro, em frente à Praça Paulo Terra',
            latitude='-22.5182670',
            longitude='-42.9774790',
            telefone='(21) 96449-0761',
            horario='Todos os dias, 11h às 15h',
            delivery=True,
            descricao=(
                "Antigo Du Posto, o Olegário's Restaurante é um dos almoços mais conhecidos do Centro de "
                "Guapimirim, em frente à Praça Paulo Terra, na esquina dos Correios. O buffet reúne pratos "
                "quentes variados, grelhados, saladas, sobremesas e opções da culinária japonesa, com "
                "delivery pela cidade. Boa parada para almoçar antes ou depois de passear pelo Centro e "
                "pelos poços da região."
            ),
            link_cardapio='https://app.anota.ai/p/olegarios-restaurante',
            instagram='@olegariosrestauranteguapi',
        ),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0038_portaria_parnaso_barreira')]
    operations = [migrations.RunPython(criar, migrations.RunPython.noop)]
