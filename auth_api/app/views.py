from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from app.serializers import UserSerializer
from rest_framework.response import Response
from django.contrib.auth.models import User

# Create your views here.

class RegisterAPIView(APIView):
    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

class JWTLogout(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def post(self,request):
        refresh=request.data['refresh']
        if refresh:
            try:
                refresh_token=RefreshToken(refresh)
                refresh_token.blacklist()
                return Response({"message":"logout successfully"},status=status.HTTP_200_OK)
            except:
                return Response({"message":"Invalid Refresh Token"},status=status.HTTP_400_BAD_REQUEST)
        else:
              return Response({"message":"Refresh Token is required"},status=status.HTTP_400_BAD_REQUEST)

class GetUser(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self,request):
        u=request.user
        serializer_instance=UserSerializer(u)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)