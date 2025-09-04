from django.urls import path
from .views import furniture_list
from . import views

urlpatterns = [
    path('', furniture_list, name='furniture_list'),
    path('socials/', views.social_list, name='social_list'),
    path('contact/', views.contact_view, name='contact'),
    path('location/', views.location_view, name='location'),
    path('cart/add/<int:furniture_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/order/', views.place_order, name='place_order'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
]
