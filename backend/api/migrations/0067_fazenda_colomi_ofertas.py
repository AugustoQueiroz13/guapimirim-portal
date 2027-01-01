from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='fazenda-colomi').update(
        introducao='Ecoturismo, hospedagem, rio, redes e passarinhar numa fazenda histórica de Guapimirim.',
        descricao_completa=(
            "A Fazenda Colomi é uma fazenda histórica de ecoturismo em Guapimirim, cercada de mata e cortada por um "
            "rio de águas limpas que desce entre pedras, com quaresmeiras floridas nas margens. O lugar tem áreas de "
            "descanso com redes coloridas, quiosques, uma torre mirante de madeira e muito verde ao redor.\n\n"
            "A fazenda recebe visitantes para vivências de ecoturismo, observação de aves, agrofloresta e eventos "
            "como o Passarinhar e cursos de jardim agroecológico, em turismo rural e de natureza feito com a "
            "comunidade local.\n\n"
            "Para quem quer ficar mais tempo, a fazenda oferece hospedagem com café da manhã e almoço, garagem, "
            "translado de jeep 4x4 e day use incluso em pacotes de feriado. A disponibilidade e os valores variam "
            "conforme a data, então consulte sempre a disponibilidade antes de ir: (21) 98252-9144."
        ),
        como_chegar='Visitação e hospedagem com reserva prévia. Consulte a disponibilidade pelo telefone (21) 98252-9144 antes de ir.',
        regras_acesso='Consulte sempre a disponibilidade de hospedagem, day use e visitação antes de ir.',
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0066_poco_esmeraldas_sem_fundo')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
