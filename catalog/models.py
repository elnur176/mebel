from django.db import models
from django.contrib.auth.models import User

class Furniture(models.Model):
    CATEGORY_CHOICES = [
        ('chair', 'Стул'),
        ('table', 'Стол'),
        ('bed', 'Кровать'),
        ('sofa', 'Диван'),
        ('wardrobe', 'Шкаф'),
    ]

    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    default = 'sofa'
    image = models.ImageField(upload_to='furniture_images/', blank=True, null=True, verbose_name="Фото")

    def __str__(self):
        return self.name

class Contact(models.Model):
    phone = models.CharField(max_length=20, default='+996500216339')
    email = models.EmailField(default='kadyrovelnur98@gmail.com')

    def __str__(self):
        return f"Телефон: {self.phone}, Email: {self.email}"

class Location(models.Model):
    address = models.CharField(max_length=255, default="г. Бишкек, ул. Ленина, 10")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, default=42.8746)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, default=74.5698)

    def __str__(self):
        return self.address

class SocialMedia(models.Model):
    platform = models.CharField(max_length=50)  # Например: Instagram
    url = models.URLField()

    def __str__(self):
        return f"{self.platform}"

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Cart #{self.id} for {self.user.username}"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    furniture = models.ForeignKey(Furniture, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.furniture.name}"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cart = models.OneToOneField(Cart, on_delete=models.CASCADE)
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    furniture = models.ForeignKey(Furniture, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.quantity} x {self.furniture.name}"
