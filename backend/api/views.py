from rest_framework import viewsets, filters, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
import os
import requests
import uuid

from .models import Turismo, TurismoFoto, Hospedagem, Comercio, Gastronomia, HorarioOnibus, CadastroGratuito, Guia, Agencia, RelatoProblema
from .serializers import (
    TurismoSerializer,
    HospedagemSerializer, 
    GastronomiaSerializer, 
    ComercioSerializer, 
    HorarioOnibusSerializer,
    CadastroGratuitoSerializer,
    GuiaSerializer,
    AgenciaSerializer,
    RelatoProblemaSerializer
)

# --- BUSCADOR GLOBAL DE SLUGS (Para URLs Limpas) ---
class EstabelecimentoGlobalView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        # Vasculha a Gastronomia
        gastronomia = Gastronomia.objects.filter(slug=slug).first()
        if gastronomia:
            data = GastronomiaSerializer(gastronomia).data
            data['tipo_global'] = 'gastronomia' # Avisa o frontend de onde veio
            return Response(data)

        # Vasculha a Hospedagem
        hospedagem = Hospedagem.objects.filter(slug=slug).first()
        if hospedagem:
            data = HospedagemSerializer(hospedagem).data
            data['tipo_global'] = 'hospedagem'
            return Response(data)

        # Vasculha o Comércio
        comercio = Comercio.objects.filter(slug=slug).first()
        if comercio:
            data = ComercioSerializer(comercio).data
            data['tipo_global'] = 'comercio'
            return Response(data)

        # Se não achar em lugar nenhum, devolve 404
        return Response({"erro": "Estabelecimento não encontrado"}, status=status.HTTP_404_NOT_FOUND)


# --- COMÉRCIO ---
class ComercioViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API para listar comércios e serviços diversos.
    """
    queryset = Comercio.objects.all().order_by('-destaque', 'nome') 
    serializer_class = ComercioSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['categoria', 'bairro', 'destaque']
    search_fields = ['nome', 'descricao', 'bairro']

# --- TURISMO ---
class TurismoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Turismo.objects.all()
    serializer_class = TurismoSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = Turismo.objects.all()
        slug = self.request.query_params.get('slug')
        if slug is not None:
            queryset = queryset.filter(slug=slug)
        tipo = self.request.query_params.get('tipo')
        if tipo is not None:
            from django.db.models import Q
            queryset = queryset.filter(Q(tipo=tipo) | Q(tipo_secundario=tipo))
        return queryset.order_by('-destaque', 'nome')

# --- TRANSPORTE ---
class HorarioOnibusViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API para listar horários de ônibus, vans e trem.
    """
    queryset = HorarioOnibus.objects.all().order_by('tipo', 'destino')
    serializer_class = HorarioOnibusSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['tipo', 'destino', 'empresa']
    search_fields = ['destino', 'numero_linha', 'via']

# --- GASTRONOMIA ---
class GastronomiaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API para listar restaurantes e bares.
    """
    queryset = Gastronomia.objects.all().order_by('-destaque', 'nome')
    serializer_class = GastronomiaSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = [
        'categoria', 
        'bairro', 
        'delivery', 
        'vegano_vegetariano', 
        'destaque'
    ]
    search_fields = ['nome', 'especialidade', 'bairro']

# --- HOSPEDAGEM ---
class HospedagemViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API para listar pousadas, hotéis e campings.
    """
    queryset = Hospedagem.objects.all().order_by('-destaque', 'nome')
    serializer_class = HospedagemSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = [
        'tipo', 
        'bairro', 
        'pet_friendly', 
        'cafe_da_manha',
        'destaque'
    ]
    search_fields = ['nome', 'descricao', 'bairro']

# --- CADASTRO GRATUITO ---
class CadastroGratuitoViewSet(viewsets.ModelViewSet):
    queryset = CadastroGratuito.objects.all().order_by('-criado_em')
    serializer_class = CadastroGratuitoSerializer
    http_method_names = ['post', 'get', 'patch', 'delete']

    def get_permissions(self):
        # Cadastro público só para criar; listar, editar e apagar exige login
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]

# --- CHECKOUT PLANO OURO (INFINITEPAY) ---
class CriarCheckoutOuroView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        precos = {'GUIA': (4900, 'Plano Guia Anual - Guia Guapimirim'), 'OURO': (14900, 'Plano Destaque Ouro Anual - Guia Guapimirim'), 'AGENCIA': (19900, 'Plano Agência Anual - Guia Guapimirim')}
        plano = request.data.get('plano', 'OURO')
        if plano not in precos:
            return Response({'erro': 'Plano inválido'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = CadastroGratuitoSerializer(data=request.data)
        if serializer.is_valid():
            cadastro = serializer.save(plano=plano, status_pagamento='PENDENTE')
            # Guia com CADASTUR não paga: fica pendente de conferência do registro
            if plano == 'GUIA' and cadastro.cadastur:
                return Response({'status': 'Cadastro recebido. Guia com CADASTUR não paga, aguardando conferência do registro.'}, status=status.HTTP_201_CREATED)
            
            # Gerar Order NSU único
            order_nsu = f"GUIA-{cadastro.id}-{uuid.uuid4().hex[:8].upper()}"
            cadastro.order_id = order_nsu
            cadastro.save()

            # Chamada para API da InfinitePay
            payload = {
                "handle": "eletrofox",
                "items": [
                    {
                        "quantity": 1,
                        "price": precos[plano][0],
                        "description": precos[plano][1]
                    }
                ],
                "order_nsu": order_nsu,
                "customer": {
                    "name": cadastro.nome,
                    "email": cadastro.email if cadastro.email else "",
                    "phone_number": "".join(filter(str.isdigit, cadastro.telefone))
                },
                "redirect_url": f"{os.getenv('FRONTEND_URL', 'https://guiaguapimirim.com.br').rstrip('/')}/anuncie?status=success", 
                "webhook_url": f"{os.getenv('BACKEND_URL', 'https://guapimirim-portal.onrender.com').rstrip('/')}/api/webhook/infinitepay/"
            }

            try:
                response = requests.post(
                    "https://api.checkout.infinitepay.io/links",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code in [200, 201]:
                    data = response.json()
                    return Response({"url": data.get("url")}, status=status.HTTP_201_CREATED)
                else:
                    return Response({"erro": "Erro na InfinitePay", "detalhes": response.text}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({"erro": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# --- WEBHOOK INFINITEPAY ---
class InfinitePayWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        data = request.data
        order_nsu = data.get("order_nsu")
        capture_method = data.get("capture_method")
        paid_amount = data.get("paid_amount")

        # Verifica se existe order_nsu e se o pagamento cobriu o valor
        precos = {'GUIA': 4900, 'OURO': 14900, 'AGENCIA': 19900}
        cadastro_conf = CadastroGratuito.objects.filter(order_id=order_nsu).first() if order_nsu else None
        valor_minimo = precos.get(cadastro_conf.plano, 14900) if cadastro_conf else 14900
        if order_nsu and capture_method and paid_amount and int(paid_amount) >= valor_minimo:
            cadastro = CadastroGratuito.objects.filter(order_id=order_nsu).first()
            if cadastro and cadastro.status_pagamento != 'APROVADO':
                # Atualizar status de pagamento
                cadastro.status_pagamento = 'APROVADO'
                cadastro.save()

                # Publicar usando o método centralizado do modelo
                cadastro.publicar_estabelecimento()
                
                return Response({"status": "Aprovado e publicado com sucesso!"}, status=status.HTTP_200_OK)
        
        return Response({"status": "Recebido. Nenhuma ação executada."}, status=status.HTTP_200_OK)
from .models import Evento
from .serializers import EventoSerializer
class EventoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Evento.objects.filter(ativo=True)
    serializer_class = EventoSerializer
    permission_classes = [AllowAny]


# --- GUIAS E AGÊNCIAS ---
class GuiaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Guia.objects.filter(ativo=True).order_by('-destaque', 'nome')
    serializer_class = GuiaSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        qs = super().get_queryset()
        atracao = self.request.query_params.get('atracao')
        if atracao:
            qs = qs.filter(atracoes__slug=atracao)
        return qs.distinct()


class AgenciaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Agencia.objects.filter(ativo=True).order_by('-destaque', 'nome')
    serializer_class = AgenciaSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        qs = super().get_queryset()
        atracao = self.request.query_params.get('atracao')
        if atracao:
            qs = qs.filter(atracoes__slug=atracao)
        return qs.distinct()








































# --- RELATO DE PROBLEMA (formulário público, leitura só com login) ---
class RelatoProblemaViewSet(viewsets.ModelViewSet):
    queryset = RelatoProblema.objects.all()
    serializer_class = RelatoProblemaSerializer
    http_method_names = ['post', 'get', 'patch', 'delete']

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]



class UploadFotoTemporarioView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        slug = request.data.get('slug')
        foto = request.FILES.get('foto')
        galeria = request.data.get('galeria')
        if not slug or not foto:
            return Response({'erro': 'slug e foto obrigatorios'}, status=400)
        obj = Turismo.objects.filter(slug=slug).first()
        if not obj:
            return Response({'erro': 'nao encontrado'}, status=404)
        if galeria:
            tf = TurismoFoto(turismo=obj)
            tf.arquivo = foto
            tf.save()
            return Response({'ok': True, 'url': tf.arquivo.url})
        obj.foto = foto
        obj.save()
        return Response({'ok': True, 'url': obj.foto.url})
