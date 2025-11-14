from rest_framework.serializers import ModelSerializer
from.models import *


class TODO_Serializer(ModelSerializer):
    class Meta:
        model = TODO_model
        fields = '__all__'


class Institute_Serializer(ModelSerializer):

    class Meta:
        model = Institute
        fields = '__all__'

