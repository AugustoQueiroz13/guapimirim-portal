from django.db import migrations


def revisar(apps, schema_editor):
    Comercio = apps.get_model('api', 'Comercio')
    Comercio.objects.filter(nome__icontains='Loja Teste').delete()
    descricoes = {
        'Casa e Vídeo': 'Eletrodomésticos, eletrônicos e utilidades para casa no Centro.',
        'Drogaria Dubairro Vale': 'Farmácia e perfumaria na rua principal do Vale das Pedrinhas.',
        'Drogaria Pacheco': 'Farmácia no Centro, com medicamentos e perfumaria.',
        'Mercado da Bahiana': 'Mercado na Vila Olímpia aberto todos os dias até as 22h.',
        'Mercado do Haroldo': 'Mercado com padaria na Avenida do Sol, Vila Olímpia.',
        'Rio Sul Supermercados': 'Supermercado na Avenida Dedo de Deus, Centro.',
        'SOS CHAVEIRO': 'Chaveiro no Centro, cópias de chaves e abertura de fechaduras.',
        'Super Terê Frutas': 'Supermercado e hortifruti na Avenida Dedo de Deus, Centro.',
        'Supermercado Novo Vale': 'Supermercado no Vale das Pedrinhas para o dia a dia.',
        'Vira Lar Parada Modelo': 'Utilidades para casa e variedades em Parada Modelo.',
    }
    for nome, descricao in descricoes.items():
        Comercio.objects.filter(nome=nome).update(descricao=descricao)
    Comercio.objects.filter(nome='Rio Sul Supermercados').update(
        bairro='Centro',
        endereco='Avenida Dedo de Deus, 347, Centro, Guapimirim - RJ',
        latitude=-22.524272, longitude=-42.980927,
        instagram='https://www.instagram.com/riosulguapi',
        horario_funcionamento='Segunda a sábado, 7h às 21h30. Domingo, 7h às 17h.',
    )
    Comercio.objects.filter(nome='Super Terê Frutas').update(
        endereco='Avenida Dedo de Deus, 161, Centro, Guapimirim - RJ',
        instagram='https://terefrutas.com.br/',
        horario_funcionamento='Segunda a sábado, 7h às 21h. Domingo, 7h às 17h.',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0031_comercio_vale_vila'),
    ]

    operations = [
        migrations.RunPython(revisar, migrations.RunPython.noop),
    ]
