from django.db import migrations


def ajustar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.filter(slug='paraisodaserrarestaurantepanoramico').update(
        latitude=-22.4659120,
        longitude=-42.9976670,
        especialidade='Buffet panorâmico, cafeteria, lanchonete e delicatessen',
        descricao=(
            'Restaurante panorâmico na BR-116, km 90, com buffet de almoço e vista para a Serra dos Órgãos e o Dedo de Deus. '
            'No mesmo espaço funciona o Paraíso Café, cafeteria, lanchonete e delicatessen com lanches e produtos da região, '
            'para uma parada a qualquer hora da subida ou descida da serra.'
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0057_desfaz_troca_galeria_museu_parnaso')]
    operations = [migrations.RunPython(ajustar, migrations.RunPython.noop)]
