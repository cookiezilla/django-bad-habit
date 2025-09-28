from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from .models import ProgressRecord, ProgressFailureHistory
from .serializers import ProgressFailureCreateSerializer, ProgressDetailSerializer

from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Progress"])
@method_decorator(csrf_exempt, name='dispatch')
class ProgressFailureUpdateView(APIView):
    serializer_class = ProgressFailureCreateSerializer
    permission_classes = (IsAuthenticated,)

    def post(self, request, *args, **kwargs):
        user_id = request.user.id
        serializer = ProgressFailureCreateSerializer(data=request.data, context={'user_id': user_id})

        if serializer.is_valid():
            try:
                serializer.save()
                return Response(status=status.HTTP_200_OK)
            except Exception as e:
                return Response( { "error": str(e) }, status=status.HTTP_401_UNAUTHORIZED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(tags=["Progress"])
class ProgressDetailView(APIView):
    serializer_class = ProgressDetailSerializer
    permission_classes = (IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        habit_pk = self.kwargs.get('pk')

        try:
            progress = ProgressRecord.objects.select_related('habit').get(habit=habit_pk)
            progress_history = ProgressFailureHistory.objects.filter(progress_id=progress.id)

            serializer = ProgressDetailSerializer({
                "progress": progress,
                "history": progress_history
            })
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ProgressRecord.DoesNotExist as e:
            return Response({ "error": str(e) }, status=status.HTTP_400_BAD_REQUEST)