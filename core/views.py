from rest_framework import viewsets
from .models import Lp
from .serializers import LpSerializer

class LpViewSet(viewsets.ModelViewSet):
    queryset = Lp.objects.all()
    serializer_class = LpSerializer

