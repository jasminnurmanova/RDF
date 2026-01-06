from django.shortcuts import render
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    UpdateAPIView,
    RetrieveAPIView,
    DestroyAPIView,
RetrieveUpdateDestroyAPIView,ListCreateAPIView
)
from products.serializers import ProductSerializer
from .models import Product

class ProductList(ListAPIView):
    serializer_class = ProductSerializer
    queryset=Product.objects.all()

class ProductDetail(RetrieveAPIView):
    serializer_class = ProductSerializer
    queryset=Product.objects.all()
    lookup_field = 'pk'

class ProductCreate(CreateAPIView):
    serializer_class = ProductSerializer
    queryset=Product.objects.all()

class ProductUpdate(UpdateAPIView):
    serializer_class = ProductSerializer
    queryset=Product.objects.all()
    lookup_field = 'pk'


class ProductRUD(RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer
    queryset=Product.objects.all()
    lookup_field = 'pk'

class ProductLC(ListCreateAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
