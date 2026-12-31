from rest_framework import serializers
from .models import User
from rest_framework.validators import UniqueValidator

class UserRegistrationSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(
        validators=[
            UniqueValidator(
                queryset=User.objects.all(),
                message='This email is already registered.'
            )
        ]
    )

    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={'input_type': 'password'}
    )

    class Meta:
        model =  User
        fields = ['id','email', 'password', 'first_name','last_name']
        read_only_fields=['id']

    def create(self, validated_data):
        password = validated_data.pop('password')

        user = User.objects.create_user(password=password,**validated_data)

        return user