from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='travessia-teresopolis-guapimirim',
        defaults=dict(
            nome='Travessia Teresópolis x Guapimirim',
            bairro='Soberbo, Garrafão e Limoeiro',
            endereco='Início atrás do restaurante Paraíso da Serra, perto do Mirante do Soberbo, BR-116',
            introducao='Descida da serra do Soberbo ao Limoeiro passando pela Véu da Noiva do Garrafão e pela Cachoeira da Concórdia.',
            descricao_completa=(
                "A Travessia Teresópolis x Guapimirim é a descida clássica da serra entre as duas cidades: começa "
                "atrás do restaurante panorâmico Paraíso da Serra, perto do Mirante do Soberbo, a cerca de 890 metros "
                "de altitude, e termina no Limoeiro, em Guapimirim, a cerca de 60 metros. São de 10 a 14 km conforme "
                "os desvios para os poços, quase tudo descendo, com desnível negativo de cerca de 900 metros.\n\n"
                "O caminho alterna ruas internas de bairro, estradas de paralelepípedo e trilhas de mata fechada, "
                "sempre descendo. Por volta do km 3 fica o desvio para a Cachoeira Véu da Noiva do Garrafão, com seus "
                "poços, entre eles o Poço Sem Fundo, pequeno, estreito e bem profundo, aos pés de uma das cascatas. "
                "Seguindo a descida, por volta do km 6,5, chega-se à Cachoeira da Concórdia, que termina no Poço das "
                "Esmeraldas, de água verde-esmeralda e fundo, com saltos de até 9 metros. Da Concórdia em diante o "
                "caminho segue até o Limoeiro, perto da entrada do condomínio Alpha 2.\n\n"
                "É uma travessia de mão única, então planeje a logística: deixe um carro no final, combine transfer "
                "ou vá com guia. O tempo de caminhada fica entre 3 e 4h30, e com paradas para banho nas cachoeiras "
                "o passeio passa fácil de 6 horas. Leve água, lanche, calçado com boa aderência e leve todo o lixo "
                "de volta. Evite fazer a travessia com chuva ou logo depois dela, quando as pedras ficam escorregadias "
                "e os rios sobem."
            ),
            como_chegar=(
                "Início atrás do restaurante Paraíso da Serra, na BR-116, perto do Mirante do Soberbo: siga a rua "
                "atrás do restaurante sempre descendo até a bifurcação; quando o asfalto termina, a trilha começa à "
                "esquerda e é bem sinalizada. O término é no Limoeiro, em Guapimirim. Como é mão única, organize "
                "antes o transporte de volta ou deixe um veículo no final."
            ),
            tipo='TRILHA',
            dificuldade='MODERADO',
            tempo_visita='3 a 4h30 de caminhada; 6h ou mais com banhos',
            latitude=-22.4659120,
            longitude=-42.9976670,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito',
            regras_acesso='Travessia de mão única, sem controle de acesso. Leve o lixo de volta e evite dias de chuva.',
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0064_alambique_serra_verde_endereco')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
