from django.db import migrations, models

def marcar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug__in=['capela-de-santana-do-bananal','igreja-nossa-senhora-da-ajuda','capela-nossa-senhora-da-conceicao-do-soberbo']).update(tipo_secundario='CAPELA')

class Migration(migrations.Migration):
    dependencies = [('api', '0048_horarios_missas_capelas')]
    operations = [
        migrations.AddField(model_name='turismo', name='tipo_secundario', field=models.CharField(blank=True, choices=[('POCO_CACHOEIRA','Poço / Cachoeira'),('TRILHA','Trilha'),('PICO_MONTANHA','Pico / Montanha'),('MIRANTE','Mirante'),('RIO','Rio'),('PARQUE','Parque / Área Protegida'),('HISTORICO','Histórico / Cultural'),('PASSEIO','Passeio'),('CAPELA','Capela')], default='', max_length=20)),
        migrations.AlterField(model_name='turismo', name='tipo', field=models.CharField(blank=True, choices=[('POCO_CACHOEIRA','Poço / Cachoeira'),('TRILHA','Trilha'),('PICO_MONTANHA','Pico / Montanha'),('MIRANTE','Mirante'),('RIO','Rio'),('PARQUE','Parque / Área Protegida'),('HISTORICO','Histórico / Cultural'),('PASSEIO','Passeio'),('CAPELA','Capela')], default='', max_length=20)),
        migrations.RunPython(marcar, migrations.RunPython.noop),
    ]
