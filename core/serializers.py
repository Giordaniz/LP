from rest_framework import serializers
from .models import Lp

class LpSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lp
        fields = ["id", "Nome", "Artista", "Genêro", "Faixas", "País", "Lançamento"]