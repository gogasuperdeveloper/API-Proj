from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Product, Category, Brand, Cart
from .serializers import ProductSerializer, CategorySerializer, BrandSerializer, CartSerializer
import logging

logger = logging.getLogger(__name__)

class AdminProductView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(ProductSerializer(product).data)
        return Response(serializer.errors)


class AdminCategoryView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            category = serializer.save()
            return Response(CategorySerializer(category).data)
        return Response(serializer.errors)


class RegisterView(APIView):
    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        password_check = request.data.get('password_check')

        if not username or not email or not password:
            return Response({'error': 'All fields required'}, status=400)

        if password != password_check:
            return Response({'error': 'Passwords do not match'}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username exists'}, status=400)

        user = User.objects.create_user(username=username, email=email, password=password)
        return Response({'message': 'User created', 'username': user.username})


class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })
        return Response({'error': 'Invalid credentials'}, status=401)


class LogoutView(APIView):
    def post(self, request):
        return Response({'message': 'Logged out'})


class ProductListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        logger.info(f"User {request.user.username} viewed products")
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        logger.info(f"User {request.user.username} creating product")
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            logger.info(f"Product {product.name} created by {request.user.username}")
            return Response(ProductSerializer(product).data)
        logger.warning(f"Product creation failed: {serializer.errors}")
        return Response(serializer.errors)


class ProductDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def put(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(ProductSerializer(product).data)
        return Response(serializer.errors)

    def delete(self, request, id):
        product = Product.objects.get(id=id)
        product.delete()
        return Response()


class CategoryListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)


class CategoryDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        category = Category.objects.get(id=id)
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    def put(self, request, id):
        category = Category.objects.get(id=id)
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            category = serializer.save()
            return Response(CategorySerializer(category).data)
        return Response(serializer.errors)

    def delete(self, request, id):
        category = Category.objects.get(id=id)
        if Product.objects.filter(category=category).exists():
            return Response({'error': 'Cannot delete category with products'})
        category.delete()
        return Response()


class BrandListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many=True)
        return Response(serializer.data)


class BrandDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        brand = Brand.objects.get(id=id)
        serializer = BrandSerializer(brand)
        return Response(serializer.data)

    def put(self, request, id):
        brand = Brand.objects.get(id=id)
        serializer = BrandSerializer(brand, data=request.data)
        if serializer.is_valid():
            brand = serializer.save()
            return Response(BrandSerializer(brand).data)
        return Response(serializer.errors)

    def delete(self, request, id):
        brand = Brand.objects.get(id=id)
        if Product.objects.filter(brand=brand).exists():
            return Response({'error': 'Cannot delete brand with products'})
        brand.delete()
        return Response()


class CartListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_id = request.GET.get('user_id', 1)
        cart_items = Cart.objects.filter(user_id=user_id, is_ordered=False)
        serializer = CartSerializer(cart_items, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CartSerializer(data=request.data)
        if serializer.is_valid():
            cart_item = serializer.save()
            return Response(CartSerializer(cart_item).data)
        return Response(serializer.errors)


class OrderListView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user_id = request.data['user_id']
        cart_items = Cart.objects.filter(user_id=user_id, is_ordered=False)
        for item in cart_items:
            item.is_ordered = True
            item.save()
        return Response()