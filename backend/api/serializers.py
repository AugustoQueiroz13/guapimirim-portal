from rest_framework import serializers
from .models import Turismo, Comercio, TurismoFoto, Hospedagem, Gastronomia, HorarioOnibus, CadastroGratuito, Guia, Agencia, RelatoProblema

class ComercioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comercio
        fields = '__all__'

class TurismoFotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TurismoFoto
        fields = ['id', 'arquivo']

class TurismoRelacionadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turismo
        fields = ['id', 'nome', 'slug', 'tipo', 'foto', 'bairro']

class TurismoSerializer(serializers.ModelSerializer):
    album = TurismoFotoSerializer(many=True, read_only=True)
    relacionadas = TurismoRelacionadaSerializer(many=True, read_only=True)

    class Meta:
        model = Turismo
        fields = '__all__'

class HorarioOnibusSerializer(serializers.ModelSerializer):
    class Meta:
        model = HorarioOnibus
        fields = '__all__'

class HospedagemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospedagem
        fields = '__all__'

class GastronomiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gastronomia
        fields = '__all__'

class CadastroGratuitoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CadastroGratuito
        fields = '__all__'
from .models import Evento
class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = '__all__'


class GuiaSerializer(serializers.ModelSerializer):
    atracoes = serializers.SlugRelatedField(many=True, read_only=True, slug_field='slug')
    class Meta:
        model = Guia
        fields = '__all__'

class AgenciaSerializer(serializers.ModelSerializer):
    atracoes = serializers.SlugRelatedField(many=True, read_only=True, slug_field='slug')
    class Meta:
        model = Agencia
        fields = '__all__'


class RelatoProblemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = RelatoProblema
        fields = '__all__'
        read_only_fields = ['id', 'resolvido', 'criado_em']
