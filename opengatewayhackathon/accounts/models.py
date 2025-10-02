from django.db import models
#from .managers import CustomUserManager
from django.contrib.auth.models import AbstractBaseUser
from phonenumber_field.modelfields import PhoneNumberField


# Create your models here.


class User(AbstractBaseUser):
    """ email, first_name, last_name, password, terms_conditions, username"""

    email           = models.EmailField(max_length=255, unique=True , verbose_name= 'emai address', error_messages={'required':'EmaiId is requirued'})
    username        = models.CharField(max_length=255, unique=True,)
    first_name      = models.Charfield(max_length = 255, default='Ms./Mr.')
    last_name       = models.CharField(max_length=255, default='rjRoss')
    phone_number    = PhoneNumberField(blank=True, null=True, default='+91 0000000000')


    terms_condition = models.BooleanField(default=False)
    is_admin        = models.BooleanField(default=False)
    is_active       = models.BooleanField(default=True)

    created_at      = models.DateField(auto_now_add=True)
    updated_at      = models.DateField(auto_now=True)
    is_verified     = models.BooleanField(default=False)
    total_login     = models.IntegerField(default=0)
    last_login      = models.DateField(blank=True, null=True)
    second_last_login = models.DateField(blank=True, null=True)


    objects = CustomUser
