from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Lp
from .serializers import LpSerializer

class LpViewSet(viewsets.ModelViewSet):
    queryset = Lp.objects.all()
    serializer_class = LpSerializer
    
    def _listar(self, **filtro):
        qs = self.get_queryset().filter(**filtro)
        page = self.paginate_queryset(qs)
        if page is not None:
            return self.get_paginated_response(self.get_serializer(page, many=True).data)
        return Response(self.get_serializer(qs, many=True).data)

    @action(detail=False, url_path=r"por-nome/(?P<nome>[^/]+)")
    def por_nome(self, request, nome=None):
        return self._listar(Nome__icontains=nome)

    @action(detail=False, url_path=r"por-artista/(?P<artista>[^/]+)")
    def por_artista(self, request, artista=None):
        return self._listar(Artista__icontains=artista)

    @action(detail=False, url_path=r"por-genero/(?P<genero>[^/]+)")
    def por_genero(self, request, genero=None):
        return self._listar(Genêro__iexact=genero)

    @action(detail=False, url_path=r"por-faixas/(?P<qtd>\d+)")
    def por_faixas(self, request, qtd=None):
        return self._listar(Faixas=int(qtd))

    @action(detail=False, url_path=r"por-pais/(?P<pais>[^/]+)")
    def por_pais(self, request, pais=None):
        return self._listar(País__iexact=pais)

    @action(detail=False, url_path=r"por-lancamento/(?P<ano>\d{4})")
    def por_lancamento(self, request, ano=None):
        return self._listar(Lançamento__year=int(ano))