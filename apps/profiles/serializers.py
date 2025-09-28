from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from django.db import transaction, IntegrityError

from apps.profiles.models import UserProfile, UserAccount
from django.utils import timezone
from datetime import timezone as dt_timezone

class UserProfileEmailReadSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True)


class UserProfilePasswordCreateSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True, validators=[
        UniqueValidator(queryset=UserAccount.objects.all(), message='This email already exists')  # set a better message that is less risky
    ])
    first_name = serializers.CharField(max_length=100, required=True)
    last_name = serializers.CharField(max_length=100, required=True)
    password = serializers.CharField(max_length=128, required=True)

    def create(self, validated_data):
        #add a group of permissions too
        try:
            with transaction.atomic():

                user = UserAccount.objects.create_user(
                    email=validated_data['email'],
                    password=validated_data['password'],
                    first_name=validated_data['first_name'],
                    last_name=validated_data['last_name'],
                    is_staff = False,
                    is_superuser = False,
                    is_active = True,
                )

                UserProfile.objects.create(user=user)

                return user
        except IntegrityError:
            raise Exception("It was not possible to create the user")


class AuthTokenReadSerializer(serializers.Serializer):
    token = serializers.CharField(required=True)
    expiration = serializers.DateTimeField(required=True)
    expiration_unix = serializers.SerializerMethodField()

    def get_expiration_unix(self, obj):
        if isinstance(obj, dict):
            expiration = obj.get("expiration")
        else:
            expiration = getattr(obj, "expiration", None)

        if expiration is None:
            return None

        if timezone.is_naive(expiration):
            expiration = timezone.make_aware(expiration, dt_timezone.utc)

        return int(expiration.timestamp())