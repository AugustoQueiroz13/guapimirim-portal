from django.db import migrations
import datetime

def criar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='mirante-do-limoeiro',
        defaults=dict(
            nome='Mirante do Limoeiro',
            bairro='Centro',
            endereco='Praça do Limoeiro, Centro',
            introducao='Deck de madeira junto à Praça do Limoeiro, com vista aberta para a Serra dos Órgãos e o pôr do sol sobre as montanhas.',
            descricao_completa=(
                'O Mirante do Limoeiro é um deck de madeira com guarda-corpo rústico, instalado junto à '
                'Praça do Limoeiro, no Centro de Guapimirim, ao lado da quadra de futebol da praça. '
                'De lá, a vista se abre para a cadeia da Serra dos Órgãos, com os picos desenhados no '
                'horizonte e o verde dos morros em primeiro plano. É um mirante urbano, de acesso livre '
                'e fácil, perfeito para uma parada rápida de contemplação, fotos e para assistir ao pôr '
                'do sol, quando a luz cai sobre as montanhas. Bancos de madeira completam o espaço, '
                'que funciona como ponto de encontro do bairro e combina bem com um passeio pelo Centro '
                'e pelos poços próximos, como o Poço dos Homens e o Poço das Moças.'
            ),
            como_chegar='Na Praça do Limoeiro, no Centro, junto à quadra de futebol. Acesso livre, a qualquer hora.',
            destaque=False,
            tipo='MIRANTE',
            latitude='-22.5150250',
            longitude='-42.9752590',
            dificuldade='LEVE',
            tempo_visita='15 a 30 minutos',
            custo_acesso='Gratuito',
            horario_funcionamento='Acesso livre',
            precisa_guia='NAO',
            melhor_epoca='Fim de tarde, para o pôr do sol',
            ultima_conferencia=datetime.date(2026, 12, 30),
        ),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0036_museu_von_martius_exposicao')]
    operations = [migrations.RunPython(criar, migrations.RunPython.noop)]
