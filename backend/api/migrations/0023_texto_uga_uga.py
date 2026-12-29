from django.db import migrations


def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    obj = Turismo.objects.filter(slug='poco-do-uga-uga').first()
    if obj:
        obj.introducao = 'Poço escondido entre pedras grandes na Barreira, vizinho famoso do Vale da Lua e do Escorrega, mas bem mais vazio: banho tranquilo sem lotação.'
        obj.descricao_completa = 'O Poço do Uga Uga fica na Estrada da Barreira, no mesmo corredor de cachoeiras do Vale da Lua, do Poço do Escorrega e da entrada do Parque Nacional da Serra dos Órgãos. Enquanto todo mundo vai para as vizinhas famosas, ele segue pouco conhecido e costuma ficar vazio mesmo em dia de movimento. A água cristalina corre entre pedras grandes cobertas de musgo, formando um poço calmo e sombreado, perfeito para um banho sem pressa e sem lotação. Dá para combinar a visita com os outros poços da Barreira no mesmo passeio, tudo a pé pela estrada.'
        obj.endereco = 'Estrada da Barreira, 3050, Barreira, Guapimirim - RJ'
        obj.save()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0022_trilha_do_teiu'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
