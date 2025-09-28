from drf_spectacular.types import OpenApiTypes
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from .models import HabitTemplate, Habit
from ..progress.models import ProgressRecord
from .serializers import HabitTemplateReadSerializer, HabitCreateSerializer, HabitReadSerializer

from drf_spectacular.utils import extend_schema, OpenApiExample, OpenApiResponse


@extend_schema(tags=["Habits"])
class HabitTemplateListView(APIView):
    serializer_class = HabitTemplateReadSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get(self, request, *args, **kwargs):
        habits = HabitTemplate.objects.all()
        serializer = HabitTemplateReadSerializer(habits, many=True)
        return Response(serializer.data)


@extend_schema(
    tags=["Habits"],
    responses={status.HTTP_200_OK: HabitReadSerializer},
    examples=[
        OpenApiExample(
            "Sample",
            value={
                "time_saving": 14,
                "money_saving": {
                    "USD": {"name": "US Dollar", "symbol": "$", "value": 125},
                    "EUR": {"name": "Euro", "symbol": "€", "value": 90}
                },
                "habits": [
                    {
                        "habit_user_id": 3,
                        "habit_name": "No coffee",
                        "progress_id": 12,
                        "start_date": "2025-09-01T08:00:00Z",
                        "objective_days": 30,
                        "objective_category": "MONEY",
                        "objective_value": 5,
                        "last_failure_date": None,
                        "currency": {"id": 1, "code": "USD", "name": "US Dollar", "symbol": "$"}
                    }
                ]
            }
        )
    ],
    methods=["GET"]
)
@extend_schema(
    tags=["Habits"],
    request=HabitCreateSerializer,
    responses={status.HTTP_201_CREATED:
        OpenApiResponse(
            response=OpenApiTypes.OBJECT,
            examples=[
                OpenApiExample(
                    "Sample",
                    value={ "habit_id": 1 },
                    response_only=True,
                )
            ],
            description="Created",
        )},
    methods=["POST"]
)
class HabitListCreateView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        user_id = request.user.id
        qs = ProgressRecord.objects.with_habits_from_user(user_id)
        serializer = HabitReadSerializer(qs)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        user_id = request.user.id
        serializer = HabitCreateSerializer(data=request.data, context={'user_id': user_id})

        if serializer.is_valid():
            try:
                habit = serializer.save()
                return Response(
                    data={ "id": habit.id },
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response(
                    { "error": str(e) }
                )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@extend_schema(tags=["Habits"])
class HabitDeleteView(APIView):
    permission_classes = (IsAuthenticated,)

    def delete(self, request, *args, **kwargs) -> Response:
        user_id = request.user.id
        habit_pk = self.kwargs.get('pk')
        try:
            habit = Habit.objects.get(id=habit_pk)
            if habit.user.id == user_id:
                habit.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            else:
                return Response(status=status.HTTP_400_BAD_REQUEST)
        except Habit.DoesNotExist as e:
            return Response({ "error": str(e) }, status=status.HTTP_404_NOT_FOUND)