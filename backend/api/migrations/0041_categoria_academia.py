from django.db import migrations, models

SLUGS = ['academia-performance', 'academia-moving', 'academia-ribeiro-zeroaofit', 'bvolt-academia', 'power-gym-academia']

def mover(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Comercio.objects.filter(slug__in=SLUGS).update(categoria='ACADEMIA')

class Migration(migrations.Migration):
    dependencies = [('api', '0040_academias_guapimirim')]
    operations = [
        migrations.AlterField(model_name='comercio', name='categoria', field=models.CharField(choices=[('MERCADO', 'Mercado'), ('FARMACIA', 'Farmácia'), ('PETSHOP', 'Pet-Shop'), ('VESTUARIO', 'Vestuário'), ('ELETRONICOS', 'Eletrônicos'), ('SERVICOS', 'Serviços'), ('ACADEMIA', 'Academia'), ('VARIEDADES', 'Variedades')], default='VARIEDADES', max_length=50)),
        migrations.RunPython(mover, migrations.RunPython.noop),
    ]
