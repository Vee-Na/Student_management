from django.shortcuts import render
from django.contrib.auth import authenticate
from .serializers import ProfileSerializer
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from . models import Profile
from rest_framework_simplejwt.tokens import RefreshToken

class LoginView(APIView):

    permission_classes=[AllowAny]

    def post(self,request,*args,**kwargs):

        username=request.data.get('username')

        password=request.data.get('password')

        data={'msg':'check credentials again'}

        if not username and not password:
            return  Response(data,status=400)

        profile=(Profile.objects.filter(username__iexact=username).first())

        user=None

        if profile:
            user=authenticate(username=profile.username,password=profile.password)

        if user:
            refresh_token = RefreshToken.for_user(user)
            data = {
                'refresh_token': str(refresh_token),
                'access_token': str(refresh_token.access_token),
                'role': user.role,
            }
            return Response(data, status=200)

        return Response({'msg': 'invalid credentials'}, status=400)

class UserRegistrationView(APIView):
    permission_classes=[AllowAny]
    serializer_class=ProfileSerializer

    def post(self,request,*args,**kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.save()
            data={'msg': 'account successfully created'}
            return Response(data, status=201)


        return Response(serializer.errors, status=400)







