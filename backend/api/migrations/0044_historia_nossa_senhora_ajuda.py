from django.db import migrations
import datetime

def atualizar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    Turismo.objects.filter(slug='igreja-nossa-senhora-da-ajuda').update(
        nome='Capela de Nossa Senhora da Ajuda',
        bairro='Vale das Pedrinhas',
        endereco='Parque Nossa Senhora da Ajuda, Vale das Pedrinhas',
        introducao='Fundada em 1647 pelos irmãos Gago, é a origem de Guapimirim e a padroeira da cidade.',
        descricao_completa=(
            'A história de Guapimirim começa aqui. Em 1647, os irmãos Pedro e Estêvão Gago ergueram a '
            'capela em homenagem a Nossa Senhora da Ajuda, protetora dos navegantes portugueses, perto do '
            'rio Sernambetiba, atual rio Guapimirim, cujo nome vem do tupi agûapé\'ymirim, o rio pequeno '
            'dos aguapés. Ao redor da capela nasceu o povoado que, em 1696, virou a Freguesia de Nossa '
            'Senhora da Ajuda de Aguapeí-Mirim, o primeiro núcleo do que hoje é a cidade. Demolida em ruínas '
            'em 1714, a capela foi reconstruída a partir de 1726 sobre o Outeiro de Grumixamas, com obras '
            'concluídas em 1747. Epidemias de febre no início do século XX esvaziaram a região e a igreja '
            'voltou às ruínas; a edificação atual, de fachada branca com detalhes em amarelo e azul, foi '
            'inaugurada em 1990 e tombada pelo patrimônio estadual em 1989. Nossa Senhora da Ajuda é a '
            'padroeira de Guapimirim, e a capela, no Vale das Pedrinhas, é o marco mais antigo da fé e da '
            'ocupação da cidade.'
        ),
        como_chegar='No Parque Nossa Senhora da Ajuda, Vale das Pedrinhas. Respeite o caráter religioso do local e os horários de celebração.',
        ultima_conferencia=datetime.date(2026, 12, 30),
    )

class Migration(migrations.Migration):
    dependencies = [('api', '0043_historia_capela_santana')]
    operations = [migrations.RunPython(atualizar, migrations.RunPython.noop)]
