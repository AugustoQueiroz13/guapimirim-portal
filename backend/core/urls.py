from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
from rest_framework.routers import DefaultRouter
from api.views import (
    TurismoViewSet, 
    HospedagemViewSet, 
    GastronomiaViewSet, 
    ComercioViewSet, 
    HorarioOnibusViewSet,
    CadastroGratuitoViewSet,
    EventoViewSet,
    GuiaViewSet,
    AgenciaViewSet,
    EstabelecimentoGlobalView, # <-- Nossa classe mágica importada aqui
    CriarCheckoutOuroView,
    InfinitePayWebhookView,
    RelatoProblemaViewSet,
    UploadFotoTemporarioView
)

router = DefaultRouter()
# Endpoints da API
router.register(r'turismo', TurismoViewSet)
router.register(r'hospedagem', HospedagemViewSet)
router.register(r'gastronomia', GastronomiaViewSet)
router.register(r'comercio', ComercioViewSet)
router.register(r'cadastros-gratuitos', CadastroGratuitoViewSet, basename='cadastro-gratuito')
router.register(r'eventos', EventoViewSet, basename='eventos')
router.register(r'guias', GuiaViewSet, basename='guias')
router.register(r'agencias', AgenciaViewSet, basename='agencias')

# Corrigindo o conflito: agora o Next.js encontrará os horários de ônibus em /api/horarios/
router.register(r'horarios', HorarioOnibusViewSet)
router.register(r'relatos', RelatoProblemaViewSet, basename='relatos')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Nossa rota global para as URLs limpas (DEVE vir antes do include do router)
    path('api/estabelecimento/<str:slug>/', EstabelecimentoGlobalView.as_view(), name='estabelecimento-global'),
    
    # Rotas de Integração com InfinitePay
    path('api/checkout-ouro/', CriarCheckoutOuroView.as_view(), name='checkout-ouro'),
    path('api/webhook/infinitepay/', InfinitePayWebhookView.as_view(), name='webhook-infinitepay'),

    path('api/upload-foto-temporario-31dez/', UploadFotoTemporarioView.as_view()),
    path('api/', include(router.urls)),

    # Servir arquivos de mídia (fotos) em desenvolvimento e produção
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]