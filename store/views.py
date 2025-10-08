from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product, Category, Brand, Cart


class ProductListView(APIView):
    def get(self, request):
        products = Product.objects.all()
        data = []
        for product in products:
            data.append({
                'id': product.id,
                'name': product.name,
                'price': str(product.price),
                'stock': product.stock,
                'category': product.category.name,
                'brand': product.brand.name
            })
        return Response(data)

    def post(self, request):
        product = Product.objects.create(
            name=request.data['name'],
            price=request.data['price'],
            stock=request.data['stock'],
            category_id=request.data['category_id'],
            brand_id=request.data['brand_id']
        )
        return Response({
            'id': product.id,
            'name': product.name
        })


class ProductDetailView(APIView):
    def get(self, request, id):
        product = Product.objects.get(id=id)
        return Response({
            'id': product.id,
            'name': product.name,
            'price': str(product.price),
            'stock': product.stock,
            'category': product.category.name,
            'brand': product.brand.name
        })

    def delete(self, request, id):
        product = Product.objects.get(id=id)
        product.delete()
        return Response()


class CategoryListView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        data = []
        for category in categories:
            data.append({
                'id': category.id,
                'name': category.name
            })
        return Response(data)

    def post(self, request):
        category = Category.objects.create(
            name=request.data['name']
        )
        return Response({
            'id': category.id,
            'name': category.name
        })


class CategoryDetailView(APIView):
    def delete(self, request, id):
        category = Category.objects.get(id=id)
        if Product.objects.filter(category=category).exists():
            return Response({'error': 'Cannot delete category with products'})
        category.delete()
        return Response()


class BrandListView(APIView):
    def get(self, request):
        brands = Brand.objects.all()
        data = []
        for brand in brands:
            data.append({
                'id': brand.id,
                'name': brand.name
            })
        return Response(data)

    def post(self, request):
        brand = Brand.objects.create(
            name=request.data['name']
        )
        return Response({
            'id': brand.id,
            'name': brand.name
        })


class BrandDetailView(APIView):
    def delete(self, request, id):
        brand = Brand.objects.get(id=id)
        if Product.objects.filter(brand=brand).exists():
            return Response({'error': 'Cannot delete brand with products'})
        brand.delete()
        return Response()


class CartListView(APIView):
    def get(self, request):
        user_id = request.GET.get('user_id', 1)
        cart_items = Cart.objects.filter(user_id=user_id, is_ordered=False)
        data = []
        for item in cart_items:
            data.append({
                'id': item.id,
                'product_id': item.product.id,
                'product_name': item.product.name,
                'price': str(item.product.price),
                'quantity': item.quantity
            })
        return Response(data)

    def post(self, request):
        cart_item = Cart.objects.create(
            user_id=request.data['user_id'],
            product_id=request.data['product_id'],
            quantity=request.data.get('quantity', 1)
        )
        return Response({
            'id': cart_item.id
        })


class CartBuyView(APIView):
    def post(self, request):
        user_id = request.data['user_id']
        cart_items = Cart.objects.filter(user_id=user_id, is_ordered=False)
        for item in cart_items:
            item.is_ordered = True
            item.save()
        return Response()