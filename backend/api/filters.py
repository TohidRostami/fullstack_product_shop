import django_filters
from api.models import Product, Order

class ProductFilter(django_filters.FilterSet):
    class Meta:
        model = Product
        fields = {
            'name' : ['iexact', 'icontains'],
            'price': ['exact', 'lt','gt', 'range'],
        }
        
class OrderFilter(django_filters.FilterSet):
    class Meta:
        model = Order
        fields ={
            'status' : ['exact'],
            'created_at' : ['lt','gt','exact'],
        }