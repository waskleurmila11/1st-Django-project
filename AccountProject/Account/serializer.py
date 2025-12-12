from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=["password","first_name","last_name","email","username"]
    def create(self,validate_data):
        user=User.objects.create_user(**validate_data,is_active=False)
        return user
    

class OTPVerify_serilizer(serializers.ModelSerializer):
    otp=serializers.CharField(max_length=6)

class LoginSerializer(serializers.ModelSerializer):
    email=serializers.EmailField()
    password=serializers.CharField(write_only=True)