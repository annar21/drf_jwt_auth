from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "id", "email", "password"
        extra_kwargs = {
            "password": {
                "write_only": True
            }
        }

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data["email"],
            password=validated_data['password']
        )


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, data):
        user = User.objects.filter(email=data["email"]).first()
        if not user:
            raise serializers.ValidationError("User does not exist")

        if not user.check_password(data["password"]):
            raise serializers.ValidationError("Incorrect password!!!!")

        return user


def generate_tokens(user):
    refresh_token = RefreshToken.for_user(user)
    return {
        "refresh": str(refresh_token),
        "access": str(refresh_token.access_token)
    }