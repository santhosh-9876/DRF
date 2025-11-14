from rest_framework.serializers import ModelSerializer
from.models import *

class Mobile_Serializer(ModelSerializer):
    class Meta:

        model = Mobile
        fields = '__all__'


# post and put
class Upcoming_Mobile_Serializer(ModelSerializer):

    class Meta:

        model = Upcoming_Mobiles
        fields = '__all__'

# get
class Upcoming_Mobile_Serializer(ModelSerializer):

    mobile_data = Mobile_Serializer()

    class Meta:

        model = Upcoming_Mobiles
        fields = '__all__'