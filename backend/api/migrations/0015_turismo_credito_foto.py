from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0014_turismo_campos_etapa1'),
    ]

    operations = [
        migrations.AddField(
            model_name='turismo',
            name='credito_foto',
            field=models.CharField(blank=True, default='', max_length=300),
        ),
    ]
