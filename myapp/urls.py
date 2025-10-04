from django.urls import path
from .views import (
    RegisterView, Base, Login, Logout, ProfileView, EditProfileView,
    ActivityLogView, ProductCreateView, ProductListView, ProductUpdateView,
    ProductDeleteViews, DetailView
)

urlpatterns = [
    path('', Base.as_view(), name='base'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', Login.as_view(), name='login'),
    path('logout/', Logout.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/edit/', EditProfileView.as_view(), name='edit_profile'),
    path('logs/', ActivityLogView.as_view(), name='logs'),
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/create/', ProductCreateView.as_view(), name='create'),
    path('products/<int:pk>/', DetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDeleteViews.as_view(), name='product_delete'),
]
