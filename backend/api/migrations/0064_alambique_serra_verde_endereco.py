from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='alambique-serra-verde').update(
        bairro='Orindi, Parada Modelo',
        endereco='Estrada Rio-Friburgo, km 12, Orindi, Parada Modelo',
        latitude=-22.572802,
        longitude=-42.885295,
        introducao='Cachaça artesanal de alambique na Estrada Rio-Friburgo, com visita e degustação.',
        descricao_completa=(
            "O Alambique Serra Verde produz cachaça artesanal em Guapimirim, na Estrada Rio-Friburgo, altura do "
            "km 12, no Orindi, em Parada Modelo. À frente do alambique está o Seu Fernando, que se apaixonou pela "
            "cachaça em Minas Gerais e foi se especializar por lá, com cursos de blend, sommelier e cachacier, "
            "antes de montar a produção na serra.\n\n"
            "O local recebe visitantes para conhecer o processo de produção e degustar as cachaças, e costuma "
            "entrar nos roteiros de turismo rural da cidade. É um programa que combina com o passeio pela Estrada "
            "Rio-Friburgo e com a compra de produtos locais em Parada Modelo."
        ),
        como_chegar=(
            "Pela Estrada Rio-Friburgo (RJ-122), sentido Friburgo, até o km 12, no Orindi, em Parada Modelo. "
            "A visita é agendada: confirme dias e horários com o alambique antes de ir."
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0063_link_suite_lista_hospedagem')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
