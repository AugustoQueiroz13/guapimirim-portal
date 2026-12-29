from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0013_alter_cadastrogratuito_email'),
    ]

    operations = [
        migrations.AddField(model_name='turismo', name='tipo', field=models.CharField(blank=True, choices=[('POCO_CACHOEIRA', 'Poço / Cachoeira'), ('TRILHA', 'Trilha'), ('PICO_MONTANHA', 'Pico / Montanha'), ('MIRANTE', 'Mirante'), ('RIO', 'Rio'), ('PARQUE', 'Parque / Área Protegida'), ('HISTORICO', 'Histórico / Cultural'), ('PASSEIO', 'Passeio')], default='', max_length=20)),
        migrations.AddField(model_name='turismo', name='latitude', field=models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True)),
        migrations.AddField(model_name='turismo', name='longitude', field=models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True)),
        migrations.AddField(model_name='turismo', name='dificuldade', field=models.CharField(blank=True, choices=[('LEVE', 'Leve'), ('MODERADO', 'Moderado'), ('DIFICIL', 'Difícil'), ('TECNICO', 'Técnico')], default='', max_length=20)),
        migrations.AddField(model_name='turismo', name='tempo_visita', field=models.CharField(blank=True, default='', help_text='Ex: 2 a 3 horas', max_length=100)),
        migrations.AddField(model_name='turismo', name='distancia_trilha', field=models.CharField(blank=True, default='', help_text='Ex: 1,2 km ida e volta', max_length=100)),
        migrations.AddField(model_name='turismo', name='custo_acesso', field=models.CharField(blank=True, default='', help_text='Ex: Gratuito, com identificação', max_length=200)),
        migrations.AddField(model_name='turismo', name='horario_funcionamento', field=models.CharField(blank=True, default='', max_length=200)),
        migrations.AddField(model_name='turismo', name='precisa_guia', field=models.CharField(blank=True, choices=[('NAO', 'Não precisa'), ('RECOMENDADO', 'Recomendado'), ('OBRIGATORIO', 'Obrigatório na prática')], default='', max_length=20)),
        migrations.AddField(model_name='turismo', name='link_oficial', field=models.URLField(blank=True, default='', max_length=500)),
        migrations.AddField(model_name='turismo', name='regras_acesso', field=models.TextField(blank=True, default='')),
        migrations.AddField(model_name='turismo', name='melhor_epoca', field=models.CharField(blank=True, default='', max_length=200)),
        migrations.AddField(model_name='turismo', name='alerta_seguranca', field=models.TextField(blank=True, default='')),
        migrations.AddField(model_name='turismo', name='ultima_conferencia', field=models.DateField(blank=True, null=True)),
        migrations.AddField(model_name='turismo', name='relacionadas', field=models.ManyToManyField(blank=True, to='api.turismo')),
    ]
