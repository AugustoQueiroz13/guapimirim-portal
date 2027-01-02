from django.db import migrations


def cadastrar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')

    Turismo.objects.update_or_create(
        slug='escalavrado',
        defaults=dict(
            nome='Escalavrado',
            bairro='Complexo do Dedo de Deus, Parnaso',
            endereco='Parque Nacional da Serra dos Órgãos, acesso pela BR-116, Guapimirim',
            introducao='Primeiro cume do Big Four, com 1.406 metros, subida íngreme de escalaminhada com vista para o Dedo de Deus.',
            descricao_completa=(
                "O Escalavrado é o primeiro dos quatro grandes cumes do Complexo do Dedo de Deus, o Big Four da "
                "Serra dos Órgãos, junto com o Dedo de Nossa Senhora, o Dedo de Deus e a Cabeça de Peixe. Com "
                "1.406 metros de altitude, fica em Guapimirim, dentro do Parque Nacional da Serra dos Órgãos, e "
                "é bem visível da rodovia Rio-Teresópolis, a BR-116, que corta o parque.\n\n"
                "É o cume mais acessível dos quatro, mas não é uma trilha comum: são cerca de 2,4 km de trilha "
                "com aproximadamente 600 metros de desnível, quase tudo em escalaminhada sobre rochas, com "
                "trechos expostos a queda e lances curtos de escalada. Do cume, a vista alcança o Dedo de Deus, "
                "o Dedo de Nossa Senhora, o Garrafão, a Cabeça de Peixe e a Agulha do Diabo, além do vale do "
                "rio Soberbo e, em dias claros, a Baía de Guanabara.\n\n"
                "Para fazer a subida é preciso enviar previamente ao parque o Termo de Conhecimento de Riscos e "
                "Normas, o TCRN do Complexo do Dedo de Deus, e dar baixa ao final da atividade. Quem não tem "
                "experiência em escalaminhada e medo de altura deve ir com guia certificado. Evite dias de "
                "chuva ou rocha molhada, quando os trechos ficam muito escorregadios."
            ),
            como_chegar=(
                "O acesso é pela BR-116, na subida da serra. O costume é estacionar no restaurante Paraíso da "
                "Serra e descer cerca de 2 km pelo acostamento até a entrada da trilha, sinalizada na margem da "
                "rodovia. Não há sinal de celular no trecho, então combine o resgate ou a volta antes. Antes da "
                "atividade, envie o termo de riscos ao Parnaso e, ao terminar, dê baixa por e-mail ou numa das "
                "sedes do parque."
            ),
            tipo='PICO_MONTANHA',
            tipo_secundario='TRILHA',
            dificuldade='DIFICIL',
            tempo_visita='4 a 6 horas, ida e volta',
            latitude=-22.4783,
            longitude=-43.00358,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito, com termo de riscos prévio',
            regras_acesso='Escalaminhada com exposição a queda. Envie o TCRN ao Parnaso antes e dê baixa ao final; leve o lixo de volta.',
            melhor_epoca='Temporada de montanha, de abril a setembro',
        ),
    )

    Turismo.objects.update_or_create(
        slug='dedo-de-nossa-senhora',
        defaults=dict(
            nome='Dedo de Nossa Senhora',
            bairro='Complexo do Dedo de Deus, Parnaso',
            endereco='Parque Nacional da Serra dos Órgãos, acesso pela BR-116, Guapimirim',
            introducao='O Dedinho, com 1.320 metros, menor dos quatro grandes cumes e subida por escalada artificial fixa.',
            descricao_completa=(
                "O Dedo de Nossa Senhora, carinhosamente chamado de Dedinho, é o menor dos quatro grandes cumes "
                "do Complexo do Dedo de Deus, o Big Four da Serra dos Órgãos, com 1.320 metros de altitude. "
                "Fica em Guapimirim, dentro do Parque Nacional da Serra dos Órgãos, entre o Escalavrado e o "
                "Dedo de Deus, e foi conquistado em 1934.\n\n"
                "Apesar de ser o menor, não é o mais fácil: a aproximação é uma caminhada semi-pesada de cerca "
                "de duas horas por mata fechada até a base da rocha, seguida de lances de escalada artificial "
                "fixa e cabos de aço até o cume. Do topo, a vista é uma das mais bonitas da serra, com o Dedo "
                "de Deus bem em frente, além do Garrafão, da Cabeça de Peixe e da Agulha do Diabo.\n\n"
                "É uma atividade de montanhismo técnico, que pede equipamento de escalada completo e "
                "experiência, ou um guia credenciado. Para acessar os picos do Complexo do Dedo de Deus pela "
                "BR-116 é obrigatório enviar previamente ao parque o Termo de Conhecimento de Riscos e Normas, "
                "o TCRN, e dar baixa ao final da atividade."
            ),
            como_chegar=(
                "A entrada da trilha fica na margem da BR-116, na subida da serra, perto do quilômetro 92 da "
                "rodovia Rio-Teresópolis, sinalizada por placa. O ponto de encontro mais usado é o restaurante "
                "Paraíso da Serra, de onde se caminha pela rodovia até o início da trilha. Envie o termo de "
                "riscos ao Parnaso antes da atividade e dê baixa ao terminar."
            ),
            tipo='PICO_MONTANHA',
            tipo_secundario='TRILHA',
            dificuldade='TECNICO',
            tempo_visita='Dia todo, cerca de 8 a 10 horas',
            latitude=-22.4783,
            longitude=-43.0096,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito, com termo de riscos prévio',
            regras_acesso='Escalada artificial fixa com cabos de aço. Equipamento completo e experiência, ou guia credenciado; envie o TCRN ao Parnaso antes.',
            melhor_epoca='Temporada de montanha, de abril a setembro',
        ),
    )

    Turismo.objects.update_or_create(
        slug='dedo-de-deus',
        defaults=dict(
            nome='Dedo de Deus',
            bairro='Complexo do Dedo de Deus, Parnaso',
            endereco='Parque Nacional da Serra dos Órgãos, acesso pela BR-116, Guapimirim',
            introducao='O símbolo da Serra dos Órgãos, com 1.692 metros, marco fundador do montanhismo brasileiro.',
            descricao_completa=(
                "O Dedo de Deus é a montanha mais famosa da Serra dos Órgãos: com 1.692 metros de altitude, seu "
                "contorno lembra uma mão apontando o dedo indicador para o céu. Fica em Guapimirim, dentro do "
                "Parque Nacional da Serra dos Órgãos, e faz parte do Big Four, os quatro grandes cumes do "
                "complexo, junto com o Escalavrado, o Dedo de Nossa Senhora e a Cabeça de Peixe. A primeira "
                "escalada documentada foi em 9 de abril de 1912, por cinco montanhistas teresopolitanos, e é "
                "considerada o marco fundador do montanhismo brasileiro. O pico é Patrimônio Natural Nacional "
                "desde 2002.\n\n"
                "Chegar ao cume é escalada de verdade. A via mais frequentada é a Face Leste, com a variante "
                "Maria Cebola: depois de cerca de 45 minutos de trilha íngreme até a base dos cabos de aço, "
                "são trechos de cabo, escalaminhada até a base do Polegar e cerca de 200 metros de escalada em "
                "oito enfiadas, por chaminés, diedros, fendas e aderência, até o cume. A descida é feita de "
                "rapel pela via Teixeira, a via da conquista.\n\n"
                "Não é uma aventura para iniciantes: pede experiência em rocha, equipamento completo e, para a "
                "maioria das pessoas, um guia certificado. Para acessar os picos do Complexo do Dedo de Deus "
                "pela BR-116 é obrigatório enviar previamente ao parque o Termo de Conhecimento de Riscos e "
                "Normas, o TCRN, e dar baixa ao final. Para quem não escala, o programa é contemplar o Dedo do "
                "Mirante do Soberbo, na BR-116."
            ),
            como_chegar=(
                "O acesso é pela BR-116, na subida da serra. O costume é estacionar no Paraíso das Plantas ou "
                "no restaurante Paraíso da Serra e descer pelo acostamento, passando pela Santinha, até a "
                "entrada discreta da trilha. São cerca de 45 minutos de trilha forte até a base dos cabos de "
                "aço. Envie o termo de riscos ao Parnaso antes da atividade e dê baixa ao terminar."
            ),
            tipo='PICO_MONTANHA',
            tipo_secundario='TRILHA',
            dificuldade='TECNICO',
            tempo_visita='Dia todo, 10 horas ou mais conforme a cordada',
            latitude=-22.47137,
            longitude=-43.00793,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito, com termo de riscos prévio',
            regras_acesso='Escalada técnica com cabos de aço e rapel. Experiência em rocha e equipamento completo, ou guia certificado; envie o TCRN ao Parnaso antes.',
            melhor_epoca='Temporada de montanha, de abril a setembro',
        ),
    )

    Turismo.objects.update_or_create(
        slug='cabeca-de-peixe',
        defaults=dict(
            nome='Cabeça de Peixe',
            bairro='Complexo do Dedo de Deus, Parnaso',
            endereco='Parque Nacional da Serra dos Órgãos, acesso pela BR-116, Guapimirim',
            introducao='Com 1.680 metros, é o cume mais escondido do Big Four, ao lado do Dedo de Deus.',
            descricao_completa=(
                "A Cabeça de Peixe é um dos quatro grandes cumes do Complexo do Dedo de Deus, o Big Four da "
                "Serra dos Órgãos, com 1.680 metros de altitude. Fica em Guapimirim, dentro do Parque Nacional "
                "da Serra dos Órgãos, bem ao lado do Dedo de Deus, a cerca de 320 metros dele, e foi conquistada "
                "em 1931 pelo Centro Excursionista Brasileiro. É a mais escondida das quatro montanhas.\n\n"
                "A subida é íngreme do começo ao fim: cerca de 3 km ida e volta com aproximadamente 700 a 800 "
                "metros de ganho de elevação, alternando caminhada pesada, escalaminhada e lances de escalada "
                "em chaminé e fenda, com um mirante no caminho de onde o Dedo de Deus aparece bem ao lado. O "
                "trecho final passa pela boca do peixe, a passagem entre as rochas que dá nome à montanha, e a "
                "descida inclui rapel.\n\n"
                "É uma das montanhas mais técnicas do parque e não tem ponto de água no caminho: leve pelo "
                "menos 2 litros por pessoa, anorak e lanterna de cabeça. Para acessar os picos do Complexo do "
                "Dedo de Deus pela BR-116 é obrigatório enviar previamente ao parque o Termo de Conhecimento de "
                "Riscos e Normas, o TCRN, e dar baixa ao final da atividade."
            ),
            como_chegar=(
                "A trilha começa na margem da BR-116, na subida da serra, ao lado da Santinha, e segue pelo "
                "leito do rio até os trechos de escalada. O estacionamento mais usado é o do Paraíso das "
                "Plantas ou o do restaurante Paraíso da Serra. Envie o termo de riscos ao Parnaso antes da "
                "atividade e dê baixa ao terminar."
            ),
            tipo='PICO_MONTANHA',
            tipo_secundario='TRILHA',
            dificuldade='TECNICO',
            tempo_visita='8 a 10 horas, ida e volta',
            latitude=-22.4696,
            longitude=-43.0109,
            precisa_guia='RECOMENDADO',
            custo_acesso='Gratuito, com termo de riscos prévio',
            regras_acesso='Escalaminhada e escalada em chaminé, sem água no caminho. Equipamento completo e experiência, ou guia credenciado; envie o TCRN ao Parnaso antes.',
            melhor_epoca='Temporada de montanha, de abril a setembro',
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0069_portais_credito_foto')]
    operations = [migrations.RunPython(cadastrar, migrations.RunPython.noop)]
