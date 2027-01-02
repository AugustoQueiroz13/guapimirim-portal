from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.update_or_create(
        slug='portais-de-hercules',
        defaults=dict(
            nome='Portais de Hércules',
            bairro='Parnaso, Serra dos Órgãos',
            endereco='Parque Nacional da Serra dos Órgãos, acesso pela sede de Teresópolis',
            introducao='Mirante a cerca de 1.900 metros com talvez a melhor vista do Dedo de Deus, do Dedo de Nossa Senhora e do Escalavrado.',
            descricao_completa=(
                "Os Portais de Hércules são um mirante do Parque Nacional da Serra dos Órgãos, em área do "
                "município de Guapimirim, perto da divisa com Petrópolis, a cerca de 1.900 metros de altitude. "
                "É considerado talvez o ponto do parque de onde se tem a melhor vista do Dedo de Deus, do Dedo "
                "de Nossa Senhora e do Escalavrado, além da Cabeça de Peixe, do São Pedro, da Pedra do Garrafão, "
                "do São João, do Cavalo Branco e da Coroa dos Frades. O nome vem de um rosto esculpido nas "
                "rochas que, olhando com atenção, lembra Hércules, o semideus da mitologia grega.\n\n"
                "Não é um passeio curto: o mirante fica no caminho da Travessia Petrópolis x Teresópolis, a "
                "partir do Morro do Marco, com um desvio de cerca de 2,4 km ida e volta pela trilha de ataque. "
                "Essa trilha final é discreta e pouco sinalizada, com alguns totens orientando o caminho sobre "
                "lajeados e trechos de capim: desce na ida e sobe forte na volta. O mirante fica à beira de um "
                "precipício, sem nenhuma infraestrutura, e a exposição ao sol no trecho é alta. Há uma fonte de "
                "água no caminho, mas ela pode estar seca no inverno, então siga abastecido.\n\n"
                "É uma trilha pesada, para montanhistas com bom condicionamento e experiência de navegação. "
                "Em dias de neblina o risco de se perder no trecho final é alto, e o parque recomenda guia "
                "experiente no trecho entre os Castelos do Açu e a Pedra do Sino. Sente-se nas pedras, mantenha "
                "distância da borda e aproveite uma das vistas mais bonitas da Serra dos Órgãos."
            ),
            como_chegar=(
                "O acesso é pela sede do Parnaso em Teresópolis, seguindo a Travessia Petrópolis x Teresópolis "
                "no sentido inverso: sobe-se a trilha da Pedra do Sino, com cerca de 11 km da sede até o abrigo "
                "do Sino, e depois o trecho técnico da travessia, passando pelo Vale das Antas, Morro do "
                "Dinossauro, Elevador, Morro da Luva e Vale da Luva, até o Morro do Marco. De lá, um desvio de "
                "cerca de 2,4 km ida e volta leva ao mirante. É um percurso longo e técnico, normalmente feito "
                "dentro da travessia completa, com pernoite nos abrigos ou campings de montanha do parque. "
                "Consulte as regras de reserva e acesso do Parnaso antes de ir."
            ),
            tipo='TRILHA',
            tipo_secundario='MIRANTE',
            dificuldade='TECNICO',
            tempo_visita='Dentro da travessia, com pernoite; desvio de 1h30 a 3h a partir do Morro do Marco',
            latitude=-22.482838,
            longitude=-43.045789,
            precisa_guia='RECOMENDADO',
            custo_acesso='Conforme regras do Parnaso',
            regras_acesso='Trilha final pouco sinalizada e mirante à beira de precipício. Leve água, proteção solar e o lixo de volta; evite dias de neblina.',
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0067_fazenda_colomi_ofertas')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
