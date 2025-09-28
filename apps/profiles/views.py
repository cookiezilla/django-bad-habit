from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

from .models import UserAccount
from .serializers import UserProfilePasswordCreateSerializer, AuthTokenReadSerializer, UserProfileEmailReadSerializer

from knox.models import AuthToken
from knox.views import LogoutView as KnoxLogoutView, LogoutView
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Accounts"])
class UserAccountEmailRegisterView(APIView):
    serializer_class = UserProfilePasswordCreateSerializer

    def post(self, request):
        user_profile_serializer = UserProfilePasswordCreateSerializer(data=request.data)
        if user_profile_serializer.is_valid():
            user = user_profile_serializer.save()

            obj, token = AuthToken.objects.create(user=user)
            expiration = obj.expiry

            token_serializer = AuthTokenReadSerializer(data={'token': token, 'expiration': expiration})
            if token_serializer.is_valid():
                return Response(token_serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response(token_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(user_profile_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=["Accounts"])
class UserAccountEmailLoginView(APIView):
    serializer_class = UserProfileEmailReadSerializer

    def post(self, request):
        email_serializer = UserProfileEmailReadSerializer(data=request.data)
        if email_serializer.is_valid():
            email = email_serializer.validated_data['email']

            try:
                user = UserAccount.objects.get(email=email)

                obj, token = AuthToken.objects.create(user=user)
                expiration = obj.expiry
                token_serializer = AuthTokenReadSerializer(data={'token': token, 'expiration': expiration})
                if token_serializer.is_valid():
                    return Response(token_serializer.data, status=status.HTTP_201_CREATED)
                else:
                    return Response(token_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

            except UserAccount.DoesNotExist as e:
                return Response({ "error": str(e) }, status=status.HTTP_404_NOT_FOUND)
        else:
            return Response(email_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(tags=["Accounts"])
class UserAccountLogoutView(LogoutView):
    pass