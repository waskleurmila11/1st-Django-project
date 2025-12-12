from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken ,RefreshToken
from django.core.mail import send_mail
from django.conf import settings
from .serializer import RegisterSerializer
from .models import OTP

@api_view(['POST'])
def registerAPI(request):
    serializer=RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user=serializer.save()
        otp_code=OTP.generate_otp()
        OTP.objects.create(user=user,otp=otp_code)

        subject=" Welcome! Please verify your email"
        message=f"your OTP is :{otp_code}"
        recipient=[user.email]
        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                recipient,
                fail_silently=False
            )  
            
        except Exception as e:
            return Response({"error" : f"Email sending failed: {str(e)}"},status=400)
        return Response({"message":"user registered successfully OTP sent to email."},status=201)
    return Response(serializer.errors,status=400)
            
