from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0027_texto_armazem8'),
    ]

    operations = [
        migrations.AddField(model_name='comercio', name='foto_galeria_4', field=models.ImageField(blank=True, null=True, upload_to='galeria/comercio/')),
        migrations.AddField(model_name='gastronomia', name='foto_galeria_4', field=models.ImageField(blank=True, null=True, upload_to='galeria/gastronomia/')),
        migrations.AddField(model_name='hospedagem', name='foto_galeria_4', field=models.ImageField(blank=True, null=True, upload_to='galeria/hospedagem/')),
    ]
