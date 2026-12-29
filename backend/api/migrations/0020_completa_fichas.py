from django.db import migrations


GASTRO = [
    ('Belzeburguer', '@comabelzeburger', 'Quarta a domingo, 19h às 0h', '', 'Hamburgueria artesanal com delivery noturno e especiais do mês. Boa pedida para fechar o dia depois das cachoeiras.'),
    ('Docinhos da Vovó Rosa', '@docinhosdavovorosa', 'Segunda a sábado, 9h às 19h', '', 'Doceria tradicional desde 2002, com docinhos, tortas, salgados e café no Centro. Também monta kits para festas e encomendas.'),
    ('Dona Deli', '@restaurantedonadeli', 'Todos os dias, 11h às 16h', '', 'Restaurante de culinária da fazenda no Bananal, com buffet no almoço em ambiente rústico e familiar.'),
    ('Feira do Produtor Rural de Guapimirim', '', 'Sábados e domingos, 7h às 14h', '', 'Feira de produtores locais na Estação de Parada Modelo, com hortifruti, pães, geleias, pastel e caldo de cana direto de quem produz.'),
    ("Rogério's - Bar & Restaurante", '@rogeriosbarerestaurante', 'Todos os dias, 9h às 17h', '', 'Bar e restaurante na Estrada da Barreira, perto das cachoeiras, com buffet por peso e comida brasileira caseira.'),
    ('Villa Belém', '@villabelemoficial', 'Segunda a sexta, 11h às 15h30; sábado e domingo, 11h às 16h', '', 'Restaurante e delicatessen na subida da serra, com buffet variado, churrasco, comida japonesa, sobremesas e área kids em meio à natureza.'),
    ('Açaí do Formiga', '@acaidoformiga', 'Todos os dias, 12h às 22h', 'https://acaidoformiga.menudino.com/', 'Açaí artesanal com muitos complementos, além de lanches e combos com delivery. Ponto conhecido para refrescar depois do passeio.'),
    ('Acarajé da Serra', '@restauranteacarajedaserra', 'Terça e domingo, 11h às 20h; quarta e quinta, 11h às 20h30; sexta e sábado, 11h às 23h30; segunda fechado', '', 'Restaurante de comida baiana e frutos do mar no início da subida da serra, com acarajé, moquecas e bobó de camarão.'),
    ('Adega Bacalhau da Serra', '', 'Domingo, 10h às 18h; segunda, 11h às 18h; terça e quarta, 11h às 19h; quinta, 10h às 22h; sexta e sábado, 10h às 23h', 'https://restauranteguapimirim.com.br/', 'Adega e restaurante no Shopping Ponto da Serra, com pratos de bacalhau, petiscos, vinhos e música ao vivo em dias de programação.'),
    ('Bra Gastronomia', '@bragastronomia', 'Almoço: segunda a quinta, 11h às 15h30; sexta a domingo, 11h às 16h. Pizzaria: quarta a domingo, 18h30 às 23h', '', 'Restaurante e pizzaria no Centro, com buffet completo no almoço, rodízio variado e pizzas à noite em ambiente familiar.'),
    ('Casa dos Queijos', '@casadosqueijosguapimirim', 'Segunda a quinta, sábado e domingo, 8h às 19h; sexta, 8h às 20h', '', 'Parada na rodovia Rio-Teresópolis especializada em queijos artesanais, vinhos e produtos gourmet, com lanchonete para a viagem.'),
    ('Cavana Burguer', '@cavanaburguerguapimirim', 'Todos os dias, 17h às 23h', '', 'Hambúrgueres artesanais com bacon, queijos e batatas carregadas, para comer no local ou pedir no delivery.'),
    ('Caverna do Dragão', '', 'Quarta a sexta, 14h às 23h30; sábado e domingo, 10h às 23h30', 'http://cavernaebmnabrasa.jotaja.com.br/', 'Lanchonete e petiscaria no Centro para lanches, sucos e porções em clima descontraído.'),
    ('Chafariz de Ouro', '@chafarizdeouro', 'Terça a domingo, 8h às 18h', 'http://www.chafarizdeouro.com.br/', 'Sítio restaurante na Cotia com buffet de comida caseira e mineira, área verde, piscina e espaço para passar o dia em família.'),
    ('Churrascaria Posto Parada Modelo', '@postoparadamodelo', '', '', 'Churrascaria e self-service dentro do posto na Parada Modelo, parada prática de almoço completo para quem está na estrada.'),
    ('Dom Kateco', '@domkatecobeer', 'Quarta a domingo, a partir das 18h; domingo a partir das 17h', '', 'Gastro beer no Centro com petiscos, cerveja gelada e programação de música ao vivo, karaokê, pagode, forró e sertanejo.'),
    ('Frattely', '@pizzaria_frattely', 'Terça a domingo, 18h às 0h', '', 'Pizzaria desde 2014 no Parque Fleixal, com pizzas salgadas e doces, combos e delivery pelo WhatsApp e aplicativo.'),
    ('Mega Master', '@megamaster.lounge', 'Todos os dias, 17h30 às 23h50', '', 'Lounge na Estação Cambucás com pizzas, esfihas, pratos, petiscos e drinks autorais em ambiente moderno para a noite.'),
    ('Mineiroca', '@mineirocaguapimirim', 'Todos os dias, 11h às 23h', '', 'Gastrobar na Estação Cambucás com pratos executivos, feijoada, massas, petiscos e chopp, opção prática para almoço e jantar.'),
    ('Nosso Poke', '@nossopokeofc', '', '', 'Delivery de poke havaiano em Guapimirim, com bowls de salmão e combinações frescas montadas na hora. Boa pedida leve para quem quer sair do óbvio sem sair de casa.'),
    ('Pão do Dia', '@padariadeliverypaododia', 'Todos os dias, 7h às 20h', '', 'Padaria e confeitaria artesanal com pães, croissants, bolos, salgados e cafés, em salão acolhedor no Centro. Parada certa para o café da manhã ou da tarde.'),
    ('Paraíso da Serra Restaurante Panorâmico', '@paraisodaserra_restaurante', 'Segunda a sexta, 11h às 15h; sábados, domingos e feriados, 11h às 16h', 'https://paraisodaserra.leadsfood.app/', 'Buffet variado de almoço com vista panorâmica para a Serra dos Órgãos, na subida para Teresópolis. Clássico para almoçar sem pressa apreciando a paisagem.'),
    ('Parrô', '', 'Todos os dias, 17h às 0h', 'https://app.cardapioweb.com/pizzariaparro', 'Pizzaria no Bananal com pizzas médias e família, sabores clássicos e opções doces para delivery. Opção prática para a noite na região.'),
    ('Pizza Mozzer', '@pizzamozer', '', 'http://www.pizzamozer.com.br/', 'Pizzaria tradicional da cidade que também serve hambúrgueres, frango crocante e almoço em dias de semana. Combos e rodízio sob reserva completam a casa.'),
    ('Point Do Sorvete', '', 'Todos os dias, 10h às 21h', '', 'Sorveteria na Parada Modelo com sorvetes artesanais de fabricação própria e açaí. Sobremesa gelada para refrescar depois do passeio.'),
    ('Point dos Amigos', '', 'Quarta a domingo, 18h às 0h', 'https://pedir.delivery/app/pointdosamigosguapimirim', 'Pizzaria e restaurante de clima descontraído, com pizzas e pratos brasileiros para reunir a turma. Pedidos também pelo delivery.'),
    ('Pretexto Pub', '', 'Todos os dias, 13h às 1h', 'https://shop.beetech.com.br/pretexto', 'Pub especializado em fast food, para lanches e petiscos em horário estendido até a madrugada. Ponto para esticar a noite com os amigos.'),
    ('Rafalle Pizza', '@rafallepizza', 'Todos os dias, 18h às 23h45', 'https://pedir.delivery/rafallepizza', 'Pizzaria focada em delivery noturno em Guapimirim, com pizzas salgadas e doces para pedir em casa. Funciona todos os dias no jantar.'),
    ('Restaurante e Pizzaria Rosa de Sarom', '@rosadesaromoficial', 'Terça a sábado, 10h às 23h; domingo, 18h às 23h; segunda fechado', '', 'Restaurante e pizzaria na Parada Modelo, com almoço em dias de semana e pizzas, incluindo as quadradas e combos família. Comida caseira e pizza no mesmo endereço.'),
    ('Samuquinha Lanches', '@samuquinhalanchesoficial', 'Segunda a quinta, 17h30 às 23h30; sexta a domingo, 17h30 às 0h', 'https://pedir.delivery/samuquinhalanches', 'Lanchonete conhecida pelos hambúrgueres artesanais, cachorro-quente, salgados e a maionese da casa. Fica na Praça Agnaldo Pereira, na Parada Modelo.'),
    ('Sardu Império do Fogo', '@sarduimperiodofogo', 'Domingo a quinta, 18h30 às 23h; sexta e sábado, 18h30 às 0h', 'http://app.menudino.com/sardu', 'Steakhouse de burgers artesanais e American BBQ na Estação Cambucás, com tábuas de churrasco e petiscos defumados. Para quem gosta de carne no ponto certo.'),
    ('Una Pizza', '@unapizza.delivery', 'Terça a domingo, 18h30 às 23h', 'https://linktr.ee/unapizza21', 'Pizzaria de delivery noturno em Guapimirim, com pedidos pelos aplicativos e WhatsApp. Pizza para o jantar em casa, de terça a domingo.'),
    ('Vikings Sorveteria', '', '', '', 'Sorveteria e açaíteria em Guapimirim, para gelato e açaí montado do seu jeito. Opção refrescante para os dias quentes da serra.'),
    ('Vou de Japa', '', 'Terça a domingo, 18h30 às 23h', 'https://voudejaparestaurante.ola.click/', 'Restaurante japonês na Avenida Dedo de Deus, com rodízio, temakis, sushis e sashimis, além de delivery. Referência de comida japonesa na cidade.'),
]

HOSP = [
    ('Armazém 8', '@armazem8guapi', '', ''),
    ('Bicho do Mato Suites', '@bichodomatosuitesoficial', '', 'https://bichodomatosuites.blogspot.com/'),
    ('Camping Hostel Caminho das Montanhas', '@caminhodasmontanhas_guapi', '', ''),
    ('Casa Mendes', '', '', ''),
    ('Chalés Chafariz de Ouro', '@chafarizdeouro', '', 'https://www.chafarizdeouro.com.br'),
    ('Pousada Art & Flora Garden', '@espacoarteflora', '', ''),
    ("Pousada Berro D'Água", '@pousadaberrodagua', 'Check-in a partir das 14h, check-out até 12h', ''),
    ('Pousada Camping dos Ypês', '@campingdosypes', '', ''),
    ('Pousada das Orquídeas', '@pousadadasorquideas20', '', 'https://pousadaorquideas20.com.br'),
    ('Pousada Nascente Pequena', '@pousada.nascentepequena', '', ''),
    ('Pousada Paraíso Guapi', '@pousadaparaisoguapi', 'Check-in 15h, check-out 11h', ''),
    ('Pousada Pau Brasil', '', '', ''),
    ('Pousada Recanto do Tortuga', '@recantodotortuga', '', ''),
    ('Pousada Sol Nascente', '@solnascenteguapi', '', ''),
    ('Pousada Sonho Verde', '@pousadasonhoverdeguapimirim', '', ''),
    ('Sítio dos Guedes', '', 'Check-in 17h, check-out 18h30', ''),
    ('Suíte Serra dos Órgãos', '@suite.serradosorgaos_of', '', 'https://www.airbnb.com.br/rooms/761432577025498703'),
]

def atualizar(apps, schema_editor):
    Gastronomia = apps.get_model('api', 'Gastronomia')
    Hospedagem = apps.get_model('api', 'Hospedagem')
    for nome, instagram, horario, link, descricao in GASTRO:
        obj = Gastronomia.objects.filter(nome=nome).first()
        if not obj:
            continue
        if instagram and not obj.instagram:
            obj.instagram = instagram
        if horario and not obj.horario:
            obj.horario = horario[:100]
        if link and not obj.link_cardapio:
            obj.link_cardapio = link
        if descricao and not obj.descricao:
            obj.descricao = descricao
        obj.save()
    Hospedagem.objects.filter(nome='Casa Mendes').delete()
    for nome, instagram, horario, reserva in HOSP:
        obj = Hospedagem.objects.filter(nome=nome).first()
        if not obj:
            continue
        if instagram and not obj.instagram:
            obj.instagram = instagram
        if horario and not obj.horario_funcionamento:
            obj.horario_funcionamento = horario
        if reserva and not obj.site_reserva:
            obj.site_reserva = reserva
        obj.save()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0019_campos_guias_agencias'),
    ]

    operations = [
        migrations.RunPython(atualizar, migrations.RunPython.noop),
    ]
