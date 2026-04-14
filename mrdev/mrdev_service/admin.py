from django.contrib import admin
from mrdev_service.models import mrdev_user

class mrdev_admin(admin.ModelAdmin):
    list_display=('username','email','password','new_image')

admin.site.register(mrdev_user,mrdev_admin)
# Register your models here.
