
from django.shortcuts import render


from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,ListAPIView,DestroyAPIView
from rest_framework import permissions,authentication

from account.permissions import IsAuthenticatedUser,IsOwner

from product_management.models import Product
from product_management.serializers import ProductSerializer
# Create your views here.


class ProductCreateView(CreateAPIView,ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    
    serializer_class=ProductSerializer
    queryset=Product.objects.all()


    def get_permissions(self):

        if self.request.method=="POST":
            return[IsOwner()]
        else:
            return [IsAuthenticatedUser()] 


class ProductRetreieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    serializer_class=ProductSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]
    queryset=Product.objects.all()

    