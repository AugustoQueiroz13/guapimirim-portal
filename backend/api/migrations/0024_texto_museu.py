from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    for obj in Turismo.objects.filter(nome__icontains='Von Martius'):
        obj.introducao = 'Casarão do século XIX na sede Guapimirim do Parnaso, com exposição permanente sobre o parque, maquete de toda a área e obras do botânico Von Martius.'
        obj.descricao_completa = 'O Centro de Visitantes e Museu Von Martius funciona num casarão do século XIX restaurado, antiga sede da Fazenda Barreira do Soberbo, dentro da sede Guapimirim do Parque Nacional da Serra dos Órgãos. O nome homenageia o botânico alemão Carl Friedrich Philipp von Martius, que se hospedou na fazenda em 1817 durante a expedição científica pelo Brasil e catalogou plantas que entrariam na monumental Flora Brasiliensis. Dentro, a exposição permanente reúne fotos e informações sobre o parque, uma maquete de toda a área do Parnaso, exemplares das obras de Von Martius, material sobre meio ambiente e videoteca. Há ainda um auditório para 40 pessoas, usado em cursos, palestras e atividades de educação ambiental. É a parada cultural perfeita antes ou depois do banho nos poços da sede, como o Poço Verde, e o acesso faz parte da visita ao parque, sem cobrança separada.'
        obj.save()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0023_texto_uga_uga'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
