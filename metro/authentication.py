from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.settings import api_settings
from rest_framework.exceptions import AuthenticationFailed

from .models import MetroUser


class MetroJWTAuthentication(JWTAuthentication):

    def get_user(self, validated_token):
        try:
            user_id = validated_token[api_settings.USER_ID_CLAIM]

            return MetroUser.objects.get(
                **{api_settings.USER_ID_FIELD: user_id}
            )

        except (MetroUser.DoesNotExist, KeyError):
            raise AuthenticationFailed(
                "User not found",
                code="user_not_found"
            )