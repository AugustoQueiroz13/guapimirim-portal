from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0059_cadastra_padarias_parada_modelo')]
    operations = [
        migrations.CreateModel(
            name='RelatoProblema',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('pagina_nome', models.CharField(max_length=200)),
                ('pagina_url', models.URLField(max_length=500)),
                ('tipo', models.CharField(choices=[('INFORMACAO_ERRADA', 'Informação errada'), ('HORARIO', 'Horário desatualizado'), ('FOTO', 'Foto errada ou inadequada'), ('FECHADO', 'Local fechado'), ('OUTRO', 'Outro')], default='OUTRO', max_length=30)),
                ('descricao', models.TextField()),
                ('nome_contato', models.CharField(blank=True, max_length=150)),
                ('contato', models.CharField(blank=True, help_text='E-mail ou telefone de quem relatou (opcional)', max_length=150)),
                ('resolvido', models.BooleanField(default=False)),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['-criado_em']},
        ),
    ]
