
from django.shortcuts import render

from rest_framework.generics import CreateAPIView

from account.serializer import AdminSerializer,UserSerializer

# Create your views here.

class AdminSignUpView(CreateAPIView):

    serializer_class=AdminSerializer

class UserSignUpView(CreateAPIView):

    serializer_class=UserSerializer