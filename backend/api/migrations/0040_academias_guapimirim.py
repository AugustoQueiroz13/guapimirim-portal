from django.db import migrations

ACADEMIAS = [
    dict(slug='academia-performance', nome='Academia Performance', bairro='Centro',
         endereco='Avenida Itá, 436, Centro', latitude='-22.5244970', longitude='-42.9772950',
         telefone='(21) 98418-7133', instagram='@academiaperformance_10',
         horario_funcionamento='Seg a qui 6h às 22h, sex 6h às 21h, sáb 7h às 12h, dom 9h às 13h',
         descricao='Academia de musculação e modalidades no Centro, aceita TotalPass.'),
    dict(slug='academia-moving', nome='Academia Moving', bairro='Centro',
         endereco='Rua Pedro Rufino, 40, Centro', latitude='-22.5251860', longitude='-42.9824480',
         telefone='(21) 2632-5293', instagram='@moving.academia',
         horario_funcionamento='Seg a sex 6h às 22h, sáb 8h às 13h',
         descricao='Academia no Centro com musculação e aulas, aceita Gympass.'),
    dict(slug='academia-ribeiro-zeroaofit', nome='Academia Ribeiro Zeroaofit', bairro='Parada Modelo',
         endereco='Estrada do Bananal, 2465, Parada Modelo', latitude='-22.5426960', longitude='-42.9829170',
         telefone='(21) 98947-0151', instagram='@academia_ribeiro_zeroaofit',
         horario_funcionamento='Seg a sex 6h às 22h, sáb 7h às 14h, dom 9h às 12h',
         descricao='Academia na Estrada do Bananal com musculação e treino funcional.'),
    dict(slug='bvolt-academia', nome='BVOLT Academia', bairro='Cantagalo',
         endereco='Avenida Dedo de Deus, 1500, Cantagalo, no Francis Center', latitude='-22.5316450', longitude='-42.9893770',
         telefone='(21) 99640-8986', instagram='@bvolt.academia',
         horario_funcionamento='Seg a sex 5h30 às 22h, sáb 7h às 13h, dom 9h às 12h',
         descricao='Academia moderna de musculação na Avenida Dedo de Deus.'),
    dict(slug='power-gym-academia', nome='Power Gym Academia', bairro='Quinta Mariana',
         endereco='Rua Periandro José de Moura, 767, Quinta Mariana', latitude='-22.5359590', longitude='-42.9796600',
         telefone='(21) 97633-2590', instagram='@academiaapowergym',
         horario_funcionamento='Seg a sex 5h30 às 22h, sáb 7h às 13h, dom 9h às 13h',
         descricao='Academia de musculação e funcional na Quinta Mariana.'),
]

def criar(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    for a in ACADEMIAS:
        Comercio.objects.update_or_create(slug=a.pop('slug'), defaults=dict(categoria='SERVICOS', **a))

class Migration(migrations.Migration):
    dependencies = [('api', '0039_olegarios_restaurante')]
    operations = [migrations.RunPython(criar, migrations.RunPython.noop)]
