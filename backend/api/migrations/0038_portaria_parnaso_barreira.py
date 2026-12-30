from django.db import migrations
import datetime

def criar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='portaria-do-parnaso-na-barreira',
        defaults=dict(
            nome='Portaria do Parnaso na Barreira',
            bairro='Barreira',
            endereco='Barreira, próximo à Capela Nossa Senhora da Conceição do Soberbo',
            introducao='Portão 2 de acesso à sede Guapimirim do Parque Nacional da Serra dos Órgãos, pelo bairro da Barreira, perto da Capela da Conceição.',
            descricao_completa=(
                'Além da portaria principal na BR-116, a sede Guapimirim do Parque Nacional da Serra dos '
                'Órgãos tem um segundo acesso pelo bairro da Barreira, conhecido no plano de manejo do '
                'parque como Portão 2 de Guapimirim. Ele fica nas proximidades da Capela Nossa Senhora da '
                'Conceição do Soberbo e dá acesso à mesma área de visitação da sede: o Museu Von Martius '
                'e Centro de Visitantes e as trilhas dos poços do rio Soberbo, como Poço Verde, Poço da '
                'Preguiça, Poço da Capela e Poço Mãe D\'Água. É a entrada mais próxima para quem vem pelo '
                'bairro da Barreira, sem precisar subir até o acesso da rodovia. Valem as mesmas regras da '
                'sede Guapimirim: visitação gratuita com documento de identificação, dentro do horário do '
                'parque e respeitando a lotação diária.'
            ),
            como_chegar='Pelo bairro da Barreira, nas proximidades da Capela Nossa Senhora da Conceição do Soberbo. Acesso alternativo à sede Guapimirim do Parnaso, além da portaria da BR-116.',
            destaque=False,
            tipo='PARQUE',
            latitude='-22.4958440',
            longitude='-42.9971570',
            dificuldade='LEVE',
            custo_acesso='Gratuito com identificação',
            horario_funcionamento='Terça a domingo e feriados, 8h às 16h',
            precisa_guia='NAO',
            regras_acesso='Mesmas regras da sede Guapimirim do Parnaso: entrada gratuita com documento com foto, respeitando a lotação diária e o horário do parque.',
            ultima_conferencia=datetime.date(2026, 12, 30),
        ),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0037_mirante_do_limoeiro')]
    operations = [migrations.RunPython(criar, migrations.RunPython.noop)]
