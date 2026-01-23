from functools import partial

from django.shortcuts import render
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    UpdateAPIView,
    RetrieveAPIView,
    DestroyAPIView,
RetrieveUpdateDestroyAPIView,ListCreateAPIView
)
from rest_framework import status
from rest_framework.views import APIView
from products.serializers import ProductSerializer
from .models import Product
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from rest_framework.exceptions import ValidationError




# class ProductList(ListAPIView):
#     serializer_class = ProductSerializer
#     queryset=Product.objects.all()
#
# class ProductDetail(RetrieveAPIView):
#     serializer_class = ProductSerializer
#     queryset=Product.objects.all()
#     lookup_field = 'pk'
#
# class ProductCreate(CreateAPIView):
#     serializer_class = ProductSerializer
#     queryset=Product.objects.all()
#
# class ProductUpdate(UpdateAPIView):
#     serializer_class = ProductSerializer
#     queryset=Product.objects.all()
#     lookup_field = 'pk'
#
#
# class ProductRUD(RetrieveUpdateDestroyAPIView):
#     serializer_class = ProductSerializer
#     queryset=Product.objects.all()
#     lookup_field = 'pk'
#
# class ProductLC(ListCreateAPIView):
#     serializer_class = ProductSerializer
#     queryset = Product.objects.all()


# class DeleteView(APIView):
#     def delete(self,request,pk):
#         product=Product.objects.filter(pk=pk).first()
#         if product:
#             product.delete()
#             return Response({"msg":"Tugadi"})
#         return Response({"msg":"Malumot yoq"})
#
#
# class UpdateView(APIView):
#     def put(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         serializer = ProductSerializer(car, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Product ozgartirildi',
#                 'product': serializer.data
#             }
#             return Response(data)
#
#         data = {
#             'status': status.HTTP_400_BAD_REQUEST,
#             'message': 'Product ozgartirilmadi',
#             'eror': serializer.errors
#         }
#         return Response(data)
#
#     def patch(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         serializer = ProductSerializer(instance=car, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Product ozgartirildi',
#                 'product': serializer.data
#             }
#             return Response(data)
#
#         data = {
#             'status': status.HTTP_400_BAD_REQUEST,
#             'message': 'Product ozgartirilmadi',
#             'eror': serializer.errors
#         }
#         return Response(data)



# class ListView(APIView):
#     def get(self, request):
#         cars = Product.objects.all()
#         serializer = ProductSerializer(cars, many=True)
#         data = {
#             'status': status.HTTP_200_OK,
#             'message': 'Products',
#             'count': len(cars),
#             'products': serializer.data
#         }
#         return Response(data)

#
# class DetailView(APIView):
#     def get(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         serializer = ProductSerializer(car)
#         if car:
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Car detail',
#                 'product': serializer.data
#             }
#             return Response(data)
#         return Response({
#             "success": False,
#             'message': 'bunday maxsulot mavjud emas',
#             'status': status.HTTP_204_NO_CONTENT
#         })

#
# class CreateListView(APIView):
#     def post(self, request):
#         serializer = ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             data = {
#                 'status': status.HTTP_201_CREATED,
#                 'message': 'Product yaratildi',
#                 'product': serializer.data
#             }
#             return Response(data)
#
#         data = {
#             'status': status.HTTP_400_BAD_REQUEST,
#             'message': 'Product yaratilmadi',
#             'eror': serializer.errors
#         }
#         return Response(data)
#
#     def get(self, request):
#         cars = Product.objects.all()
#         serializer = ProductSerializer(cars, many=True)
#         data = {
#             'status': status.HTTP_200_OK,
#             'message': 'Products',
#             'count': len(cars),
#             'products': serializer.data
#         }
#         return Response(data)
#
#
#
#
#
#
#
#
# class UpdateDetailDeleteView(APIView):
#     def put(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         serializer = ProductSerializer(car, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Product ozgartirildi',
#                 'product': serializer.data
#             }
#             return Response(data)
#
#         data = {
#             'status': status.HTTP_400_BAD_REQUEST,
#             'message': 'Product ozgartirilmadi',
#             'eror': serializer.errors
#         }
#         return Response(data)
#
#     def patch(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         if not car:
#             data = {
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'message': 'Product mavjud emas',
#             }
#             return Response(data)
#
#         serializer = ProductSerializer(instance=car, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Product ozgartirildi',
#                 'product': serializer.data
#             }
#             return Response(data)
#         data = {
#                 'status': status.HTTP_400_BAD_REQUEST,
#                 'message': 'Product ozgartirilmadi',
#                 'eror': serializer.errors
#             }
#         return Response(data)
#
#     def get(self, request, pk):
#         car = Product.objects.filter(pk=pk).first()
#         serializer = ProductSerializer(car)
#         if car:
#             data = {
#                 'status': status.HTTP_200_OK,
#                 'message': 'Car detail',
#                 'product': serializer.data
#             }
#             return Response(data)
#         return Response({
#             "success": False,
#             'message': 'bunday maxsulot mavjud emas',
#             'status': status.HTTP_204_NO_CONTENT
#         })
#
#     def delete(self,request,pk):
#         product=Product.objects.filter(pk=pk).first()
#         if product:
#             product.delete()
#             return Response({"msg":"Tugadi"})
#         return Response({"msg":"Malumot yoq"})



class ListView(GenericAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    def get(self,request):
        serializer=self.get_serializer(self.get_queryset(),many=True)

        data={
            'count':len(serializer.data),
            'status':status.HTTP_200_OK,
            'data':serializer.data
        }
        return Response(data)


class CreateView(GenericAPIView):
    serializer_class = ProductSerializer
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            'count': len(serializer.data),
            'status': status.HTTP_200_OK,
            'data': serializer.data
        }
        return Response(data)


class DetailDeleteUpdateView(GenericAPIView):
    serializer_class=ProductSerializer
    queryset = Product.objects.all()

    def get_object(self,pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            data={
                'status':status.HTTP_204_NO_CONTENT,
                'message':'Bu id dagi maxsulot yoq'
            }
            raise ValidationError(data)

    def get(self,request,pk):
        product=self.get_object(pk=pk)
        serializer=self.get_serializer(product)
        data={
            'status': status.HTTP_200_OK,
            'data': serializer.data
        }
        return Response(data)

    def patch(self,request,pk):
        product=self.get_object(pk=pk)
        serializer=self.get_serializer(product,
                                       data=request.data,
                                       partial=True)
        if serializer.is_valid():
            serializer.save()
            data={
                'status':status.HTTP_200_OK,
                'message':'Product ozgartirildi',
                'product': serializer.data
            }
            return Response(data)

    def put(self, request, pk):
        product = self.get_object(pk=pk)
        serializer = self.get_serializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            data = {
                'status': status.HTTP_200_OK,
                'message': 'Product ozgartirildi',
                'product': serializer.data
            }
            return Response(data)

    def delete(self,request,pk):
        product=self.get_object(pk=pk)
        if product:
            product.delete()
            return Response('Ochirildi')
        return Response('Malumot yuq')






