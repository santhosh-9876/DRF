from rest_framework.views import APIView
from rest_framework.response import Response
from.serializers import *


class Register_Views(APIView):

    def post(self,request):

        create_user = Register_Serializer(data = request.data)

        if create_user.is_valid():

            create_user.save()

            return Response('Successfully Register')
        
        else:
            return Response (create_user.errors)
        

class LoginView(APIView):

    def post(self, request):

        user = LoginSerializer(data = request.data)

        if user.is_valid():


            return Response(user.validated_data)
        
        else:

            return Response(user.errors)




