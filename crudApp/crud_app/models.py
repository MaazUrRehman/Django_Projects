from django.db import models


class Books(models.Model):
    Book_name = models.CharField(max_length=100)
    price = models.IntegerField(default=50)
