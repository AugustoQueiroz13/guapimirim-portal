from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='trilha-do-teiu',
        defaults={
            'nome': 'Trilha do Teiú',
            'tipo': 'TRILHA',
            'bairro': 'Iconha',
            'endereco': 'Iconha, Guapimirim - RJ',
            'introducao': 'Trilha leve e sinalizada que dá acesso aos Cânions da Iconha, com pórtico de entrada e ponto instagramável no Salão do Sol Nascente.',
            'descricao_completa': 'A Trilha do Teiú é o caminho sinalizado de acesso aos Cânions da Iconha, acompanhando as margens do Rio Iconha. Logo na entrada, o pórtico de madeira marca o início do percurso, e no caminho fica o Salão do Sol Nascente, ponto instagramável com balanço entre bambus. É uma trilha de dificuldade leve, boa para quem quer natureza sem esforço grande, terminando nas águas esmeraldas dos cânions.',
            'como_chegar': 'Entrada pelo pórtico da Trilha do Teiú, na Iconha, seguindo a sinalização até os Cânions da Iconha.',
            'dificuldade': 'LEVE',
            'tempo_visita': '1 a 2 horas',
            'custo_acesso': 'Gratuito',
            'precisa_guia': 'NAO',
            'regras_acesso': 'Não descarte lixo no chão, preserve o meio ambiente.',
            'alerta_seguranca': 'Atenção a pedras escorregadias perto do rio e ao risco de cabeça d\'água em dias de chuva na serra.',
            'ultima_conferencia': '2026-12-29',
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0021_novos_pocos'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
