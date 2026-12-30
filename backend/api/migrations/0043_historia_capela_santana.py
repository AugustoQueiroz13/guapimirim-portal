from django.db import migrations
import datetime

def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='capela-de-santana-do-bananal').update(
        endereco='Estrada do Bananal, Bananal',
        introducao='Capela de 1731 ligada ao Caminho do Ouro, marco da origem do povoado que deu início a Guapimirim.',
        descricao_completa=(
            'A construção da Capela de Sant\'Ana está diretamente ligada à criação de uma das versões do '
            'Caminho do Ouro que cortava o território de Guapimirim. Erguida em 1731 pelo capitão Gaspar da '
            'Silva Borges, a capela servia de ponto de parada, descanso e oração para os tropeiros que '
            'percorriam a rota entre o Porto de Piedade, em Magé, aberto em 1725, e o interior de Minas '
            'Gerais, levando a produção mineira para abastecer a Corte no Rio de Janeiro. Ao redor dela '
            'surgiu o povoado de Porto Modelo, centro comercial e religioso da época e núcleo da ocupação '
            'que séculos depois formaria a cidade. Em 1776, a rota foi percorrida por Manoel Henriques, o '
            'Mão de Luva, o contrabandista mais famoso do Brasil colonial. Os arquivos da capela guardam '
            'registros de batismos, casamentos e óbitos, incluindo os de pessoas escravizadas que '
            'trabalhavam nas fazendas da região. Nos anos 1970, a imagem original de Sant\'Ana, do século '
            'XVIII, foi roubada. Hoje a capela, de fachada simples em branco, amarelo e azul e interior '
            'preservado, é um dos marcos históricos mais importantes de Guapimirim e combina com o banho '
            'no Rio Bananal e com os restaurantes rurais do bairro.'
        ),
        ultima_conferencia=datetime.date(2026, 12, 30),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0042_telefone_moving')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
