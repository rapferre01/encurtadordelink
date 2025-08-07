from rest_framework import serializers
from .models import Urls, Usuario


class UrlsSerializer(serializers.ModelSerializer):
    class Meta:

        model = Urls
        fields = ['__all__']
        read_only_names = ['data_de_atualizacao', 'data_de_insercao']


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:

        model = Usuario
        fields = ['__all__']
        read_only = ['__all__']
