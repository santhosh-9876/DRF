from.models import *
from.serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import generics


class ToDO_Views(ModelViewSet):

    queryset = TODO_model.objects.all()

    serializer_class = TODO_Serializer


class InstituteListCreate(generics.ListCreateAPIView):
    queryset = Institute.objects.all()
    serializer_class = Institute_Serializer


# ✅ Retrieve, Update, Delete (GET, PUT, PATCH, DELETE)
class InstituteRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Institute.objects.all()
    serializer_class = Institute_Serializer


    


