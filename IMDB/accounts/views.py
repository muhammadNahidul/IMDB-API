from django.shortcuts import render
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken


from django.contrib.auth import authenticate
from django.contrib.auth.models import User
# Create your views here.

class RegisteView(APIView):
    def post(self, request):
        try:
            data= request.data
            serializer= RegisterSerializer(data=data)

            if serializer.is_valid():
                serializer.save()
                return Response({
                    'data': {},
                    'message': "user Create successfully"
                }, status=status.HTTP_201_CREATED)
            return Response({
                'data': serializer.errors,
                'message': 'Validation failed'
            })
        except Exception as e:
            return Response({
                'data': {},
                'message': f'something went wrong: {str(e)}'
            }, status=status.HTTP_400_BAD_REQUEST)
        
    def get(self, request):
        serializer= RegisterSerializer()
        return Response(serializer.data)
    
    
class LoginView(APIView):
    def post(self, request):
        email= request.data.get('email')
        password= request.data.get('password')

        if not email or not password:
            return Response({
                'message': 'email and Password required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user_obj= User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({
                'message': "Invalid Email or password"
            }, status=status.HTTP_401_UNAUTHORIZED)
        
        user= authenticate(username=user_obj.username, password=password)

        if not user:
            return Response({
                'message': 'Email and Password required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        refresh= RefreshToken.for_user(user)
        return Response({
            'message': 'Login successful',
            'username': user.username,
            'email': user.email,
            'data': {
                'token': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token)
                }
            }
        }, status=status.HTTP_200_OK)
    

    def get(self, request):
        return Response({
            'message': 'send post request with email and password to login'
        })
    