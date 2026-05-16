from rest_framework import serializers
from.models import Genero
from .models import Filme


class GeneroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genero
        fields = '__all__'
        read_only__fields = ['id', 'nome', 'descricao', 'disponivel']

class FilmeSerializer(serializers.ModelSerializer):
    genero = GeneroSerializer(read_only=True)     
    genero_id = serializers.PrimaryKeyRelatedField(
        queryset=Genero.objects.all(),
        source='genero',
        write_only=True,
        allow_null=True,
        required=False,
    )

    class Meta:
        model = Filme
        fields = [
            'id', 'titulo', 'sinopse', 'ano_lancamento', 'nota',
            'disponivel', 'criado_em', 'genero', 'genero_id',
        ]


