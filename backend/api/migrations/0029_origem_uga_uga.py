from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    obj = Turismo.objects.filter(slug='poco-do-uga-uga').first()
    if obj and 'novela' not in obj.descricao_completa:
        obj.descricao_completa += ' O nome curioso vem da novela Uga Uga, da Rede Globo, exibida em 2000, que teve cenas gravadas nos poços da Barreira, como o vizinho Poço do Escorrega. O apelido pegou entre os moradores e o poço passou a ser conhecido pelo nome da novela.'
        obj.save()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0028_galeria_4'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
