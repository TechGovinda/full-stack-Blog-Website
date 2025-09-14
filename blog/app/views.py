# from django.shortcuts import render
# from rest_framework import generics
# from .models import *
# from . serializers import *
# # Create your views here.

# # to show all blog
# class AllBlog(generics.ListAPIView):
#     queryset= Blog.objects.all()
#     serializer_class=BlogSerializer
#     # to show all category
# class AllCategory(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class=CategorySerializer

# # to create category
# class CreateCategory(generics.CreateAPIView):
#     queryset = Category.objects.all()
#     serializer_class=CategorySerializer

# class updatedeleteCategory(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Category.objects.all()
#     serializer_class=CategorySerializer

from django.shortcuts import render
from rest_framework import generics, status
from .models import Blog, Category
from .serializers import *
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
from rest_framework.views import APIView  # type: ignore
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated, IsAdminUser

User = get_user_model()


class RegisterUser(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


class LoginUser(APIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get("email")
        password = request.data.get("password")
        user = authenticate(request, email=email, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "email": user.email,
                    "role": user.is_user,
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                }
            )
        else:
            return Response({"error": "Invalid Credentials"}, status=400)


# Show all blog

# create and display all blogs
# class Add_display_Blog(generics.ListCreateAPIView):
#     queryset = Blog.objects.all()
#     serializer_class = BlogSerializer


# Show all categories
class AllCategory(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# Create category
class CreateCategory(generics.CreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# Retrieve, Update, Delete category
class UpdateDeleteCategory(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class AddBlog(generics.CreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]


class ListBlog(generics.ListAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    # permission_classes = [IsAuthenticated, IsAdminUser]


class RetrieveBlog(generics.RetrieveAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]


class UpdateBlog(generics.UpdateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]


class DeleteBlog(generics.DestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]
