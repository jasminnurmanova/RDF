from .models import Product
from .views import CreateView, ListView,DetailDeleteUpdateView
from django.urls import path

urlpatterns=[
    path('list/',ListView.as_view()),
    # path('detail/<int:pk>', ProductDetail.as_view()),
    # path('create/',ProductCreate.as_view()),
    # path('update/<int:pk>', ProductUpdate.as_view()),
    # path('rud/<int:pk>', ProductRUD.as_view()),
    # path('lc/<int:pk>', ProductLC.as_view()),
    # path('delete/<int:pk>', DeleteView.as_view()),
    # path('update/<int:pk>', UpdateView.as_view()),
    #   path('update-detail-delete/<int:pk>', UpdateDetailDeleteView.as_view()),
      path('create/', CreateView.as_view()),
      path('DetailDeleteUpdate/<int:pk>', DetailDeleteUpdateView.as_view()),

]

