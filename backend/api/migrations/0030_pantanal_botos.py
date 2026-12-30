from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='pantanal-fluminense',
        defaults={
            'nome': 'Pantanal Fluminense',
            'tipo': 'PASSEIO',
            'bairro': 'APA de Guapi-Mirim',
            'endereco': 'APA de Guapi-Mirim, fundo da Baía de Guanabara, Guapimirim - RJ',
            'latitude': -22.658091,
            'longitude': -42.995379,
            'introducao': 'Passeio de barco pelo maior manguezal do entorno da Baía de Guanabara, na APA de Guapi-Mirim, com aves, caranguejos e botos-cinza.',
            'descricao_completa': 'O Pantanal Fluminense é como ficou conhecida a Área de Proteção Ambiental de Guapi-Mirim, criada em 1984 como a primeira unidade de conservação de manguezais do Brasil. São cerca de 14 mil hectares protegendo o último grande manguezal do fundo da Baía de Guanabara, alimentado pelos rios Guapi-Macacu e Guaraí. O passeio de barco, com cerca de duas horas e meia e conduzido por barqueiros e pescadores locais cadastrados, navega pelos canais do mangue até desembocar na baía. Pelo caminho aparecem garças, colhereiros e mais de 220 espécies de aves, caranguejo-uçá, siri, jacaré-de-papo-amarelo, lontra e, na chegada à baía, os botos-cinza residentes. É ecoturismo de base comunitária: a visita valoriza quem protege o manguezal, berçário de peixes e crustáceos e filtro natural das águas da baía. Leve protetor solar, repelente, chapéu e água, e agende com antecedência com um operador local.',
            'como_chegar': 'Embarque em comunidades pesqueiras da APA de Guapi-Mirim, com agendamento prévio com operador local. A sede da APA fica na BR-493, km 12,8, Vale das Pedrinhas.',
            'dificuldade': 'LEVE',
            'tempo_visita': '2 a 3 horas de barco',
            'custo_acesso': 'Passeio pago, consulte o operador local',
            'precisa_guia': 'OBRIGATORIO',
            'regras_acesso': 'Passeio somente com barqueiros e condutores cadastrados. Não alimente nem toque nos animais e leve seu lixo de volta.',
            'alerta_seguranca': 'Use o colete salva-vidas fornecido e siga as orientações do condutor. Horários dependem da maré.',
            'melhor_epoca': 'Março a agosto, com clima mais estável',
            'ultima_conferencia': '2026-12-30',
        },
    )
    Turismo.objects.update_or_create(
        slug='observacao-de-botos',
        defaults={
            'nome': 'Observação de Botos',
            'tipo': 'PASSEIO',
            'bairro': 'Fundo da Baía de Guanabara',
            'endereco': 'Fundo da Baía de Guanabara, APA de Guapi-Mirim, Guapimirim - RJ',
            'latitude': -22.700000,
            'longitude': -43.050000,
            'introducao': 'Avistamento dos botos-cinza residentes do fundo da Baía de Guanabara durante o passeio de barco pelo manguezal da APA de Guapi-Mirim.',
            'descricao_completa': 'No fundo da Baía de Guanabara vive uma população residente de botos-cinza que não migra para outras regiões: são moradores fixos da baía, monitorados por pesquisadores da APA de Guapi-Mirim. A observação acontece durante o passeio de barco pelo Pantanal Fluminense, quando a embarcação sai dos canais do manguezal e encontra as águas abertas da baía. Com sorte e maré favorável, os botos aparecem nadando e mergulhando perto do barco, um dos momentos mais emocionantes da visita a Guapimirim. Por serem animais silvestres, o avistamento não é garantido e deve ser feito com respeito: sem perseguir, alimentar ou tentar tocar nos botos, sempre com condutores locais cadastrados.',
            'como_chegar': 'Durante o passeio de barco pelo Pantanal Fluminense, com embarque na APA de Guapi-Mirim e agendamento prévio com operador local.',
            'dificuldade': 'LEVE',
            'tempo_visita': 'Durante o passeio de 2 a 3 horas',
            'custo_acesso': 'Incluso no passeio de barco, consulte o operador local',
            'precisa_guia': 'OBRIGATORIO',
            'regras_acesso': 'Não alimente, não toque e não persiga os botos. Mantenha distância e siga as orientações do condutor.',
            'alerta_seguranca': 'Use o colete salva-vidas fornecido. O avistamento depende de maré e sorte, não é garantido.',
            'melhor_epoca': 'Março a agosto, com clima mais estável',
            'ultima_conferencia': '2026-12-30',
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0029_origem_uga_uga'),
    ]

    operations = [
        migrations.RunPython(cadastrar, migrations.RunPython.noop),
    ]
