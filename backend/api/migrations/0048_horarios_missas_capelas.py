from django.db import migrations
import datetime

def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='capela-de-santana-do-bananal').update(
        horario_funcionamento='Missas: sexta 19h, sábado 10h e 5º domingo do mês 10h',
        regras_acesso='Capela da Paróquia Nossa Senhora Aparecida, Parada Modelo. Confirme horários especiais na secretaria paroquial: WhatsApp (21) 98828-0030.',
        ultima_conferencia=datetime.date(2026, 12, 30),
    )
    Turismo.objects.filter(slug='capela-nossa-senhora-da-conceicao-do-soberbo').update(
        horario_funcionamento='Visitação no horário do Parnaso, terça a domingo e feriados 8h às 16h; missas quinzenais e na festa de 8 de dezembro',
        regras_acesso='Dentro da sede Guapimirim do Parnaso, filial da Paróquia Nossa Senhora da Ajuda. Confirme as datas das missas com o parque ou na secretaria paroquial: WhatsApp (21) 98463-1458.',
        ultima_conferencia=datetime.date(2026, 12, 30),
    )
    Turismo.objects.filter(slug='igreja-nossa-senhora-da-ajuda').update(
        horario_funcionamento='Aberta em celebrações e eventos especiais, sem missa semanal fixa',
        regras_acesso='Capela histórica sob responsabilidade da Paróquia Nossa Senhora da Piedade, em Magé. Para visitas e celebrações, confirme antes com a paróquia.',
        ultima_conferencia=datetime.date(2026, 12, 30),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0047_remove_credito_ajuda')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
