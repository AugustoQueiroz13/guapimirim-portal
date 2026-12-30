from django.db import migrations

TEXTO = (
    "O Centro de Visitantes e Museu Von Martius funciona num casarão do século XIX restaurado, "
    "antiga sede da Fazenda Barreira do Soberbo, dentro da sede Guapimirim do Parque Nacional da "
    "Serra dos Órgãos. O nome homenageia o botânico alemão Carl Friedrich Philipp von Martius, que "
    "se hospedou na fazenda em 1817, durante a expedição científica que fez pelo Brasil ao lado do "
    "zoólogo Johann Baptist von Spix. Os dois naturalistas bávaros vieram em 1817 na comitiva do "
    "casamento da arquiduquesa Leopoldina com D. Pedro I, ainda no reinado de D. João VI, e "
    "percorreram o país até 1820 catalogando plantas e animais. Desse trabalho nasceu a monumental "
    "Flora Brasiliensis, obra de referência sobre a flora brasileira. "
    "A exposição permanente do museu conta essa história com reproduções das pranchas e dos relatos "
    "da viagem, como a floresta primitiva da Serra dos Órgãos e a vista da Baía de São Sebastião, "
    "ao lado de fotos e informações sobre o parque, uma maquete de toda a área do Parnaso, "
    "exemplares das obras de Von Martius, material sobre meio ambiente e videoteca. Há ainda um "
    "auditório para 40 pessoas, usado em cursos, palestras e atividades de educação ambiental. "
    "É a parada cultural perfeita antes ou depois do banho nos poços da sede, como o Poço Verde, "
    "e o acesso faz parte da visita ao parque, sem cobrança separada."
)

def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='museu-von-martius-e-centro-de-visitantes').update(
        descricao_completa=TEXTO,
        introducao="Casarão do século XIX na sede Guapimirim do Parnaso, com exposição permanente sobre a expedição de Spix e Von Martius e maquete de toda a área do parque.",
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0035_rede_carioca')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
