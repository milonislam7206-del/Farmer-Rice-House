from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from shop.models import Product


def home(request):
    products = Product.objects.filter(available=True)
    return render(request, 'index.html', {'products': products})


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
]