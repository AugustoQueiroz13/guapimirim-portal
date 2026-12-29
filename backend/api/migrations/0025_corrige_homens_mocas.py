from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    dados = {
        'poco-dos-homens': {
            'introducao': 'Poço de acesso gratuito e muito fácil no Centro de Guapimirim, ao lado da Rua Mangaratiba.',
            'descricao_completa': 'O Poço dos Homens fica bem no Centro de Guapimirim, ao lado da Rua Mangaratiba, e é um dos banhos de rio mais fáceis da cidade: não precisa de trilha nem de guia, é chegar pela rua e entrar na água. O acesso é gratuito. Por ser tão central e simples, é perfeito para um mergulho rápido em dia de calor, combinado com um passeio pelo Centro. Como em todo poço de rio, tenha cuidado com pedras escorregadias e evite o banho em dia de chuva forte na serra, pelo risco de cabeça d\'água.',
            'como_chegar': 'Pela Rua Mangaratiba, no Centro de Guapimirim. O poço fica ao lado da rua, acesso direto e gratuito.',
            'endereco': 'Rua Mangaratiba, Centro, Guapimirim - RJ',
            'bairro': 'Centro',
            'dificuldade': 'LEVE',
            'custo_acesso': 'Gratuito',
            'precisa_guia': 'NAO',
        },
        'poco-das-mocas': {
            'introducao': 'Poço de acesso gratuito e muito fácil no Centro de Guapimirim, ao lado da Rua Mangaratiba, um pouco acima do Poço dos Homens.',
            'descricao_completa': 'O Poço das Moças fica bem no Centro de Guapimirim, ao lado da Rua Mangaratiba, um pouco acima do Poço dos Homens, e é um dos banhos de rio mais fáceis da cidade: não precisa de trilha nem de guia, é chegar pela rua e entrar na água. O acesso é gratuito. Por ser tão central e simples, é perfeito para um mergulho rápido em dia de calor, combinado com um passeio pelo Centro e com o vizinho Poço dos Homens. Como em todo poço de rio, tenha cuidado com pedras escorregadias e evite o banho em dia de chuva forte na serra, pelo risco de cabeça d\'água.',
            'como_chegar': 'Pela Rua Mangaratiba, no Centro de Guapimirim, um pouco acima do Poço dos Homens. O poço fica ao lado da rua, acesso direto e gratuito.',
            'endereco': 'Rua Mangaratiba, Centro, Guapimirim - RJ',
            'bairro': 'Centro',
            'dificuldade': 'LEVE',
            'custo_acesso': 'Gratuito',
            'precisa_guia': 'NAO',
        },
    }
    for slug, campos in dados.items():
        Turismo.objects.filter(slug=slug).update(**campos)


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0024_texto_museu'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
