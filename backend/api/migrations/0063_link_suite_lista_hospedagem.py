from django.db import migrations


def atualizar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    for obj in Gastronomia.objects.filter(slug='rogeriosbarrestaurante'):
        obj.descricao = obj.descricao.replace('[Suítes Serra dos Órgãos](/suiteserradosorgaos)', '[Suítes Serra dos Órgãos](/hospedagem)')
        obj.save()


class Migration(migrations.Migration):
    dependencies = [('api', '0062_rogerio_texto_e_suite')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
