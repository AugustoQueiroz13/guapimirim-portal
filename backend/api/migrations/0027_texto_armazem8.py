from django.db import migrations


def atualizar(apps, schema_editor):
    Hospedagem = apps.get_model('api', 'Hospedagem')
    Hospedagem.objects.filter(slug='armazem8').update(
        descricao='Hospedagem rural e restaurante no km 8 da RJ-122, na Cotia, perto da Belov. Suítes e chalés simples e aconchegantes para o fim de semana, piscina para os clientes, redes para descansar e área coberta ampla. A cozinha serve refeições feitas na hora, porções e pratos bem servidos, como peixe com molho de camarão, arroz e fritas, além de cerveja gelada. Ambiente familiar e descontraído, com som ambiente, perfeito para passar o dia, almoçar sem pressa e dormir no meio da natureza. Funciona principalmente de sexta a domingo.'
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0026_remove_alerta_interno'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
