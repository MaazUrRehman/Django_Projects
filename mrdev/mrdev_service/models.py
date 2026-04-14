from django.db import models

class mrdev_user(models.Model):
    username=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    new_image=models.FileField(upload_to="images/",max_length=250,null=True,default=None)

