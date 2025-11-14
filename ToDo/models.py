from django.db import models

class TODO_model(models.Model):

    title = models.CharField(max_length=150)
    description = models.TextField()



class Institute(models.Model):

    course =models.CharField(max_length=150)
    price = models.IntegerField()

    def __str__(self):
        return self.course

