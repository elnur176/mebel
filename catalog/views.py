from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import (
    Furniture,
    SocialMedia,
    Contact,
    Location,
    Cart,
    CartItem,
    Order,
    OrderItem,
)

def furniture_list(request):
    category = request.GET.get('category')
    if category:
        furniture = Furniture.objects.filter(category=category)
    else:
        furniture = Furniture.objects.all()

    categories = Furniture.CATEGORY_CHOICES

    return render(request, 'catalog/furniture_list.html', {
        'furniture': furniture,
        'categories': categories,
        'current_category': category,
    })

def social_list(request):
    socials = SocialMedia.objects.all()
    return render(request, 'catalog/social_list.html', {'socials': socials})

def contact_view(request):
    contact = Contact.objects.first()
    return render(request, 'catalog/contact.html', {'contact': contact})

def location_view(request):
    location = Location.objects.first()
    return render(request, 'catalog/location.html', {'location': location})

@login_required
def add_to_cart(request, furniture_id):
    furniture = get_object_or_404(Furniture, id=furniture_id)
    cart, created = Cart.objects.get_or_create(user=request.user, is_active=True)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, furniture=furniture)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

@login_required
def cart_detail(request):
    cart = Cart.objects.filter(user=request.user, is_active=True).first()
    items = cart.items.all() if cart else []

    # Добавляем поле total_price каждому элементу корзины
    for item in items:
        item.total_price = item.quantity * item.furniture.price

    # Считаем общую сумму корзины
    total_price = sum(item.total_price for item in items)

    return render(request, 'catalog/cart_detail.html', {
        'cart': cart,
        'items': items,
        'total_price': total_price,
    })

@login_required
def place_order(request):
    cart = Cart.objects.filter(user=request.user, is_active=True).first()
    if not cart or not cart.items.exists():
        return redirect('cart_detail')

    order = Order.objects.create(user=request.user, cart=cart)

    for item in cart.items.all():
        OrderItem.objects.create(order=order, furniture=item.furniture, quantity=item.quantity)

    cart.is_active = False
    cart.save()
    return redirect('order_detail', order_id=order.id)

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'catalog/order_detail.html', {'order': order})
