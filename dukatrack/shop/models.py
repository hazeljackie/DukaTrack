from django.db import models
from django.utils import timezone

from django.conf import settings
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_save

class Product(models.Model):
    name = models.CharField(max_length=100)
    name_sw = models.CharField(max_length=100, blank=True)
    buying_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    low_stock_level = models.PositiveIntegerField(default=5)

    def __str__(self):
        return self.name

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        if not self.unit_price:
            self.unit_price = self.product.selling_price
            self.unit_cost = self.product.buying_price
        super().save(*args, **kwargs)

    def _prices(self):
        if self.unit_price:
            return self.unit_price, self.unit_cost
        return self.product.selling_price, self.product.buying_price

    def total(self):
        price, cost = self._prices()
        return self.quantity * price

    def profit(self):
        price, cost = self._prices()
        return self.quantity * (price - cost)

class Expense(models.Model):
    CATEGORIES = [
        ('loss', 'Expired / damaged / stolen stock'),
        ('rent', 'Rent'),
        ('transport', 'Transport'),
        ('other', 'Other'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORIES, default='other')
    description = models.CharField(max_length=200, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(default=timezone.localdate)

    def __str__(self):
        return f"{self.get_category_display()} {self.amount}"

class Restock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='profiles/', blank=True)
    phone = models.CharField(max_length=20, blank=True)

class LoginLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    time = models.DateTimeField(auto_now_add=True)
    ip = models.CharField(max_length=60, blank=True)
    seen = models.BooleanField(default=False)

@receiver(user_logged_in)

def record_login(sender, request, user, **kwargs):
    ip = ''
    if request is not None:
        ip = request.META.get(
            'HTTP_X_FORWARDED_FOR',
            request.META.get('REMOTE_ADDR', '')
        ).split(',')[0].strip()

    LoginLog.objects.create(user=user, ip=ip)


class StockLog(models.Model):
    ACTIONS = [
        ('add', 'Product added'),
        ('in', 'Stock in'),
        ('out', 'Stock out'),
    ]

    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        related_name='logs'
    )
    product_name = models.CharField(max_length=100)
    action = models.CharField(max_length=5, choices=ACTIONS)
    change = models.IntegerField()
    quantity_after = models.IntegerField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']



@receiver(pre_save, sender=Product)
def remember_old_quantity(sender, instance, **kwargs):
    if instance.pk:
        instance._old_qty = Product.objects.filter(pk=instance.pk).values_list('quantity', flat=True).first() or 0
    else:
        instance._old_qty = 0


@receiver(post_save, sender=Product)
def log_quantity_change(sender, instance, created, **kwargs):
    change = instance.quantity - getattr(instance, '_old_qty', 0)
    if change != 0:
        StockLog.objects.create(
            product=instance,
            product_name=instance.name,
            action='add' if created else ('in' if change > 0 else 'out'),
            change=change,
            quantity_after=instance.quantity,
        )