from .models import Product
from .serializers import ProductSerializer
from rest_framework import generics
from rest_framework.permissions import IsAdminUser

class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminUser]
