from.serializers import *
from.models import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics



class Mobile_Views(APIView):

    def get(self, request, id = None):
        
        if id == None:

            all_data = Mobile.objects.all()

            data = Mobile_Serializer(all_data , many = True).data

            return Response(data)
        
        else:

            data_id = Mobile.objects.get(id= id) 

            id_data= Mobile_Serializer(data_id).data

            return Response (id_data)
        
    def post(self,requst):

        crete_data = Mobile_Serializer(data= requst.data)

        if crete_data.is_valid():

            crete_data.save()

            return Response('New Data Added')
        
        else:

            return Response(crete_data.errors)
        
    def put(self,request,id):

        old_data = Mobile.objects.get(id = id)

        update_data = Mobile_Serializer(old_data, data = request.data ,partial = True)

        if update_data.is_valid():

            update_data.save()

            return Response('Update data')
        
        else:

            return Response(update_data.errors)
    
    def delete(self,request,id):

        data_del = Mobile.objects.get(id=id)

        data_del.delete()

        return Response('Deleted')

        

        
class Upcoming_views(generics.ListCreateAPIView):

    queryset = Upcoming_Mobiles.objects.all()

    serializer_class = Upcoming_Mobile_Serializer

        
class Upcoming_mobile_views(generics.RetrieveUpdateDestroyAPIView):

    queryset = Upcoming_Mobiles.objects.all()

    serializer_class = Upcoming_Mobile_Serializer

