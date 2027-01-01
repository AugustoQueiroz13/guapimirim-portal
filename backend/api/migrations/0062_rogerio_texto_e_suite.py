from django.db import migrations


def atualizar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Hospedagem = apps.get_model('api', 'Hospedagem')
    Gastronomia.objects.filter(slug='rogeriosbarrestaurante').update(
        descricao=(
            "Tradição da Barreira desde 1980, o Rogério's é daqueles restaurantes que fazem parte da história de "
            "Guapimirim. Comandado pelo Rogério de Almeida Vidaurre, o Rogério da Barreira, serve buffet de comida "
            "da roça preparado no fogão a lenha e mantido quentinho nas panelas de barro: feijão encorpado, carnes, "
            "couve, farofa e o torresmo crocante e sequinho que virou marca da casa, além de saladas frescas e mesa "
            "de sobremesas.\n\n"
            "O ambiente é rústico e acolhedor, com mesas de toalha xadrez e salão superior para grupos de até 40 "
            "pessoas. Para quem quer esticar a estadia, a casa também recebe hóspedes na "
            "[Suítes Serra dos Órgãos](/suiteserradosorgaos), na mesma Estrada da Barreira. O restaurante fica no "
            "caminho do Poço do Padre / Escorrega e do Vale da Lua: a parada certa para o almoço depois do banho de "
            "rio, a poucos minutos da portaria do Parque Nacional da Serra dos Órgãos."
        ),
    )
    Hospedagem.objects.filter(slug='suiteserradosorgaos').update(
        latitude=-22.498171,
        longitude=-42.994993,
        descricao=(
            "Hospedagem intimista e exclusiva aos pés do Parque Nacional da Serra dos Órgãos, na Estrada da "
            "Barreira. Possui cozinha compacta e área de lazer, ideal para casais que buscam silêncio e "
            "proximidade total com as cachoeiras da Barreira, quase em frente à entrada do Poço do Padre / "
            "Escorrega. É a hospedagem vinculada ao [Rogério's Bar & Restaurante](/rogeriosbarrestaurante), "
            "tradição da Barreira desde 1980, então o almoço no fogão a lenha fica a poucos passos da suíte."
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0061_melhora_texto_pedra_do_elefante')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
