from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0017_negocios_confirmados_vivaguapi'),
    ]

    operations = [
        migrations.CreateModel(
            name='Guia',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=150)),
                ('slug', models.SlugField(blank=True, max_length=170, null=True, unique=True)),
                ('descricao', models.TextField(blank=True)),
                ('foto', models.ImageField(blank=True, null=True, upload_to='guias/')),
                ('telefone', models.CharField(blank=True, max_length=20)),
                ('whatsapp', models.CharField(blank=True, max_length=20)),
                ('email', models.EmailField(blank=True, max_length=254)),
                ('instagram', models.CharField(blank=True, max_length=100, null=True)),
                ('cadastur', models.CharField(blank=True, max_length=50)),
                ('cadastur_verificado', models.BooleanField(default=False, help_text='Selo só aparece após conferir o registro')),
                ('especialidades', models.CharField(blank=True, max_length=255)),
                ('destaque', models.BooleanField(default=False)),
                ('ativo', models.BooleanField(default=True)),
                ('atracoes', models.ManyToManyField(blank=True, related_name='guias', to='api.turismo')),
            ],
        ),
        migrations.CreateModel(
            name='Agencia',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=150)),
                ('slug', models.SlugField(blank=True, max_length=170, null=True, unique=True)),
                ('descricao', models.TextField(blank=True)),
                ('foto', models.ImageField(blank=True, null=True, upload_to='agencias/')),
                ('telefone', models.CharField(blank=True, max_length=20)),
                ('whatsapp', models.CharField(blank=True, max_length=20)),
                ('email', models.EmailField(blank=True, max_length=254)),
                ('instagram', models.CharField(blank=True, max_length=100, null=True)),
                ('cadastur', models.CharField(blank=True, max_length=50)),
                ('cadastur_verificado', models.BooleanField(default=False, help_text='Selo só aparece após conferir o registro')),
                ('especialidades', models.CharField(blank=True, max_length=255)),
                ('destaque', models.BooleanField(default=False)),
                ('ativo', models.BooleanField(default=True)),
                ('atracoes', models.ManyToManyField(blank=True, related_name='agencias', to='api.turismo')),
            ],
        ),
        migrations.AddField(
            model_name='cadastrogratuito',
            name='cadastur',
            field=models.CharField(blank=True, help_text='Registro CADASTUR do guia ou agência', max_length=50, null=True),
        ),
        migrations.AddField(
            model_name='cadastrogratuito',
            name='atracoes',
            field=models.ManyToManyField(blank=True, help_text='Atrações que o guia ou agência atende', related_name='cadastros_interessados', to='api.turismo'),
        ),
        migrations.AlterField(
            model_name='cadastrogratuito',
            name='categoria',
            field=models.CharField(choices=[('Gastronomia', 'Gastronomia'), ('Hospedagem', 'Hospedagem'), ('Comércio', 'Comércio em Geral'), ('Guia', 'Guia de Turismo'), ('Agência', 'Agência de Turismo')], max_length=50),
        ),
        migrations.AlterField(
            model_name='cadastrogratuito',
            name='plano',
            field=models.CharField(choices=[('GRATUITO', 'Gratuito'), ('OURO', 'Ouro'), ('GUIA', 'Guia'), ('AGENCIA', 'Agência')], default='GRATUITO', max_length=20),
        ),
    ]
