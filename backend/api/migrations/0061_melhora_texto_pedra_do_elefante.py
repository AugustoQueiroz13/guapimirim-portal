from django.db import migrations


def melhorar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='pedra-do-elefante').update(
        introducao="A subida curta que entrega a vista grande: em menos de uma hora de trilha, a Serra dos Órgãos inteira na sua frente, com Dedo de Deus, Dedo de Nossa Senhora, Escalavrado e Cabeça de Peixe enfileirados.",
        descricao_completa=(
            "A Pedra do Elefante, com cerca de 1.180 metros de altitude, fica no Parque Estadual dos Três Picos, "
            "em Guapimirim, a poucos metros do Mirante do Soberbo, na divisa com Teresópolis. É uma das trilhas "
            "mais recompensadoras da região pelo pouco tempo que pede: são cerca de 1,5 km de caminhada, com "
            "aproximadamente 200 metros de desnível, e o mirante principal é alcançado em 25 a 40 minutos.\n\n"
            "A trilha é bem marcada e muito frequentada nos fins de semana, mas é íngreme em mais da metade do "
            "caminho, com terreno irregular e dois trechos de corda já instalada para apoio na subida e na descida. "
            "Depois do primeiro mirante e dos pontos de corda, são mais alguns minutos até o mirante principal, "
            "o ponto da foto clássica: de lá se veem Pedra do Sino, São João, Cabeça de Peixe, Santo Antônio, "
            "Dedo de Deus, Dedo de Nossa Senhora e Escalavrado.\n\n"
            "Não há ponto de água no caminho: leve garrafa cheia e calçado com boa aderência. Evite a subida com "
            "a pedra molhada e, no verão, prefira o período da manhã, por causa das tempestades comuns à tarde na "
            "serra. Quem não conhece o percurso vai mais tranquilo acompanhado de um guia local."
        ),
        como_chegar=(
            "Estacione no Mirante do Soberbo, na BR-116, onde há vagas gratuitas. Caminhe cerca de 100 metros no "
            "sentido Além Paraíba, pela margem da rodovia com atenção ao trânsito, até a placa marrom da Pedra do "
            "Elefante e do Parque Estadual dos Três Picos. A trilha começa à direita, sinalizada. De ônibus, os "
            "carros para Teresópolis que saem da Rodoviária Novo Rio passam pelo Mirante do Soberbo: peça para "
            "descer ali."
        ),
        regras_acesso="Trilha em área do Parque Estadual dos Três Picos, gratuita e sem necessidade de agendamento. Leve seu lixo de volta e não faça fogueiras.",
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0060_relato_problema')]
    operations = [migrations.RunPython(melhorar, migrations.RunPython.noop)]
