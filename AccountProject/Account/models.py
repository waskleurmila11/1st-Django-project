from django.db import models
from django.contrib.auth.models import User
import random

class OTP(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    otp=models.CharField(max_length=6)
    created_at=models.DateTimeField(auto_now_add=True)
    @staticmethod
    def genrate_otp():
        return str(random.randint(100000,999999))

