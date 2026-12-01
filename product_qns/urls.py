"""
URL configuration for product_qns project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from rest_framework.authtoken.views import ObtainAuthToken

from account.views import AdminSignUpView,UserSignUpView

from product_management.views import ProductCreateView,ProductRetreieveUpdateDeleteView


urlpatterns = [
    path('admin/', admin.site.urls),
     #accounts
    path('account/admin/',AdminSignUpView.as_view()),
    path('account/user/',UserSignUpView.as_view()),

    # token
    path('token/',ObtainAuthToken.as_view()),

    #product
    path('product/',ProductCreateView.as_view()),
    path('product/<int:pk>/',ProductRetreieveUpdateDeleteView.as_view()),
    


]
