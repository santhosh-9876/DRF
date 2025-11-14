from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.serializers import ModelSerializer
from django.contrib.auth.models import User
from rest_framework import serializers


class Register_Serializer(ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:

        model = User
        fields = ['username','email','password',]

    def create(self,validated_data):

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


class LoginSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):

        data = super().validate(attrs)

        data.update({
            'username' :self.user.username
        })
        
        return data
