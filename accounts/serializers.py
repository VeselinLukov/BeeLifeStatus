from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

UserModel = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = UserModel
        fields = ['id', 'username', 'email', 'password']
        read_only_fields = ['id']

    def validate_email(self, email):
        if UserModel.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError('An account with this email already exists.')

        return email

    def validate_password(self, password):
        password_validation.validate_password(
            password,
            user=UserModel(
                username=self.initial_data.get('username', ''),
                email=self.initial_data.get('email', ''),
            ),
        )
        return password

    def create(self, validated_data):
        return UserModel.objects.create_user(**validated_data)
