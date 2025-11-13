from django.contrib.auth.models import User
from rest_framework import serializers


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model= User
        fields= ['username', 'email', 'password']

    def create(self, validated_data):
        user= User.objects.create_user(
            validated_data['username'],
            validated_data['email'],
            validated_data['password'],
        )
        user.save()
        return user
    
class LoginSerializer(serializers.Serializer):
    email= serializers.CharField()
    password= serializers.CharField()


    # def validate(self, attrs):
    #     return super().validate(attrs)
