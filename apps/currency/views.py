from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .serializers import CurrencyReadSerializer
from .models import Currency

from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Currency"])
class CurrencyAPIView(APIView):
    serializer_class = CurrencyReadSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get(self, request, *args, **kwargs):
        currencies = Currency.objects.all()
        serializer = CurrencyReadSerializer(currencies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)