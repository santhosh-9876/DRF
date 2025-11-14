from django.db import models

class Mobile(models.Model):

    name = models.CharField(max_length=150)
    price = models.IntegerField()


class Upcoming_Mobiles(models.Model):

    mobile_name = models.ForeignKey(Mobile,related_name='all_mobile',null=True,on_delete=models.CASCADE)

    new_varient = models.CharField(max_length=100)
    price = models.IntegerField()