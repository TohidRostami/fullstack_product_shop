from rest_framework import serializers
from .models import Product, Order, OrderItem
from drf_spectacular.utils import extend_schema_field

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields =(
            'name',
            'description',
            'price',
            'stock'
        )
        
    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name')
    product_price = serializers.DecimalField(max_digits=10, decimal_places=2,source='product.price')
    
    class Meta:
        model = OrderItem
        fields = ['product_name', 'product_price', 'quantity', 'item_subtotal']
    
    @extend_schema_field(serializers.DecimalField(max_digits=10, decimal_places=2))
    def get_item_subtotal(self, obj) -> float:
        return obj.item_subtotal

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model= Order
        fields= ['order_id', 'created_at', 'user', 'status','items', 'total_price']
        
    @extend_schema_field(serializers.DecimalField(max_digits=10, decimal_places=2))
    def get_total_price(self,obj):
        order_items = obj.items.all()
        return sum(order_item.item_subtotal for order_item in order_items)

class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()