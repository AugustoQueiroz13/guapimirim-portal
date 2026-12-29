from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0018_guias_agencias'),
    ]

    operations = [
        migrations.AddField(model_name='guia', name='idiomas', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='guia', name='experiencia', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='agencia', name='cnpj', field=models.CharField(blank=True, max_length=20)),
        migrations.AddField(model_name='agencia', name='servicos', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='cadastrogratuito', name='idiomas', field=models.CharField(blank=True, help_text='Idiomas do guia', max_length=255, null=True)),
        migrations.AddField(model_name='cadastrogratuito', name='experiencia', field=models.CharField(blank=True, help_text='Experiência do guia', max_length=255, null=True)),
        migrations.AddField(model_name='cadastrogratuito', name='cnpj', field=models.CharField(blank=True, help_text='CNPJ da agência', max_length=20, null=True)),
        migrations.AddField(model_name='cadastrogratuito', name='servicos', field=models.CharField(blank=True, help_text='Serviços da agência', max_length=255, null=True)),
    ]
