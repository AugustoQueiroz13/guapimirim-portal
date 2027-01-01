from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='poco-das-esmeraldas',
        defaults=dict(
            nome='Poço das Esmeraldas',
            bairro='Limoeiro',
            endereco='Estrada do Limoeiro, junto à Cachoeira da Concórdia',
            introducao='Poço de água verde-esmeralda onde termina a Cachoeira da Concórdia, fundo e com saltos de até 9 metros.',
            descricao_completa=(
                "O Poço das Esmeraldas é o poço onde a Cachoeira da Concórdia deságua, no Limoeiro. A água tem um tom "
                "verde-esmeralda que dá nome ao lugar, cercado de pedras grandes e mata fechada. É um poço fundo, "
                "procurado por quem gosta de saltar: há pontos de salto de até 9 metros de altura.\n\n"
                "Fica a poucos minutos da Cachoeira da Concórdia, subindo o rio, e costuma ser visitado no mesmo "
                "passeio. Também é parada da Travessia Teresópolis x Guapimirim, que desce do Soberbo passando pela "
                "Véu da Noiva do Garrafão e pela Concórdia até o Limoeiro.\n\n"
                "Por ser fundo, o poço pede respeito: confira a profundidade e o que há sob a água antes de saltar, "
                "não salte sozinho e evite o banho depois de chuva forte, quando a correnteza aumenta."
            ),
            como_chegar=(
                "Pela Estrada do Limoeiro, no mesmo acesso da Cachoeira da Concórdia: do fim da estrada são cerca de "
                "20 minutos de trilha leve até a cachoeira, e o poço fica logo ali, subindo o rio por poucos minutos."
            ),
            tipo='POCO_CACHOEIRA',
            dificuldade='LEVE',
            tempo_visita='1 a 2 horas, junto com a Concórdia',
            latitude=-22.4861127,
            longitude=-42.9806926,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito',
            regras_acesso='Poço fundo, com saltos de até 9 metros. Confira a profundidade antes de saltar e leve o lixo de volta.',
        ),
    )
    Turismo.objects.update_or_create(
        slug='poco-sem-fundo',
        defaults=dict(
            nome='Poço Sem Fundo',
            bairro='Garrafão',
            endereco='Região do Garrafão, junto às cascatas do Garrafão, corredor do rio Iconha',
            introducao='Poço pequeno, estreito e bem profundo aos pés de uma das cascatas do Garrafão.',
            descricao_completa=(
                "O Poço Sem Fundo fica aos pés de uma das cascatas do Garrafão, no bairro de mesmo nome, no alto da "
                "serra, no corredor do rio Iconha. Não é um poço grande: a área é pequena e estreita, mas a "
                "profundidade é o que chama a atenção de quem visita, e é daí que vem o nome.\n\n"
                "Ele faz parte do conjunto de quedas e poços da Cachoeira Véu da Noiva do Garrafão e é parada da "
                "Travessia Teresópolis x Guapimirim, que desce do Mirante do Soberbo até o Limoeiro passando pelo "
                "Garrafão e pela Cachoeira da Concórdia.\n\n"
                "Justamente por ser fundo e estreito, o banho pede cuidado redobrado: não entre sozinho, evite "
                "saltos sem conhecer o poço e fique fora da água depois de chuva forte."
            ),
            como_chegar=(
                "Pelo acesso da Cachoeira Véu da Noiva do Garrafão, na região do Garrafão. Quem faz a Travessia "
                "Teresópolis x Guapimirim passa pelo poço na descida do Soberbo, no trecho do Garrafão."
            ),
            tipo='POCO_CACHOEIRA',
            dificuldade='MODERADO',
            tempo_visita='30 minutos a 1 hora, junto com o Garrafão',
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito',
            regras_acesso='Poço fundo e estreito. Não entre sozinho e leve o lixo de volta.',
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0065_travessia_teresopolis_guapimirim')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
