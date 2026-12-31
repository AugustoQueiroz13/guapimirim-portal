from django.db import migrations


def ajustar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Gastronomia.objects.filter(nome__icontains='Pão do Dia').update(
        endereco='Rua Alcindo Guanabara, 55, Centro, Guapimirim - RJ',
    )
    Gastronomia.objects.update_or_create(
        slug='padariapracaniteroi',
        defaults={
            'nome': 'Padaria e Confeitaria Praça Niterói',
            'categoria': 'CAFE E PADARIA',
            'especialidade': 'Pães, bolos, doces, salgados e croissants',
            'bairro': 'Centro',
            'endereco': 'Rua Mário Alves, Praça Niterói, Centro, Guapimirim - RJ',
            'latitude': -22.5184490,
            'longitude': -42.9738420,
            'telefone': '(21) 2632-7277',
            'horario': 'Seg a sáb 6h às 21h, dom 6h30 às 13h',
            'delivery': False,
            'descricao': 'Padaria e confeitaria tradicional da Praça Niterói, com pães, bolos, doces e salgados.',
            'instagram': 'https://www.facebook.com/padariapracaniteroi',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('api', '0050_corrige_rio_sul_remove_vikings')]
    operations = [migrations.RunPython(ajustar, migrations.RunPython.noop)]
