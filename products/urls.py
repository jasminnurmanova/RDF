from .models import Product
from .views import ProductList, ProductDetail, ProductCreate, ProductUpdate,ProductRUD,ProductLC
from django.urls import path

urlpatterns=[
    path('list/',ProductList.as_view()),
    path('detail/<int:pk>', ProductDetail.as_view()),
    path('create/',ProductCreate.as_view()),
    path('update/<int:pk>', ProductUpdate.as_view()),
    path('rud/<int:pk>', ProductRUD.as_view()),
    path('lc/<int:pk>', ProductLC.as_view()),

]