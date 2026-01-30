from django.db import models

# Create your models here.
class promotoion(models.Model):
    Pro_description = models.CharField(max_length=255)
    Pro_discount = models.FloatField()

class collection(models.Model):
    CL_title = models.CharField(max_length=255)
    Cl_featured_product = models.ForeignKey(
        'Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='+')

class Product(models.Model):
    P_title = models.CharField(max_length=255)
    P_slug = models.SlugField(default='-')
    P_description = models.TextField()
    P_price = models.DecimalField(max_digits=10, decimal_places=2)
    p_inventory = models.IntegerField()
    p_update = models.DateTimeField(auto_now_add=True)
    p_collection = models.ForeignKey(collection, on_delete=models.PROTECT)
    P_promotions = models.ManyToManyField(promotoion,)


class Coustomer(models.Model):
    Membership_bronze = 'B'
    Membership_silver = 'S'
    Membership_gold = 'G'


    MEMBERSHIPS_AVAIBLE = [
        (Membership_bronze,'Bronze'),
        (Membership_silver,'Silver'),
        (Membership_gold,'Gold'),
    ]
    C_first_name = models.CharField(max_length=255)
    C_last_name = models.CharField(max_length=255)
    C_email = models.EmailField(unique=True)
    C_phone = models.CharField(max_length=12)
    C_date = models.TextField(null=True)
    C_membership = models.CharField(max_length=1, choices=MEMBERSHIPS_AVAIBLE, default=Membership_bronze)

class Order(models.Model):
    PAYMENT_STATUS_PENDING = 'P'
    PAYMENT_STATUS_COMPLETED = 'C'
    PAYMENT_STATUS_FAILED = 'F'
    PAYMENT_STATUS = [
        (PAYMENT_STATUS_PENDING,'Pending'),
        (PAYMENT_STATUS_COMPLETED,'Completed'),
        (PAYMENT_STATUS_FAILED,'Failed'),
    ]


    O_placed_at = models.DateTimeField(auto_now_add=True)
    O_payment_status = models.CharField(max_length=1, choices=PAYMENT_STATUS, default=PAYMENT_STATUS_PENDING)
    O_coustomer = models.ForeignKey(Coustomer, on_delete=models.PROTECT)

class OrderItem(models.Model):
    OI_order = models.ForeignKey(Order, on_delete=models.PROTECT)
    OI_product = models.ForeignKey(Product, on_delete=models.PROTECT)
    OI_quantity = models.PositiveSmallIntegerField()
    OI_unit_price = models.DecimalField(max_digits=10, decimal_places=2)


class Address(models.Model):
    A_street = models.CharField(max_length=255)
    A_city = models.CharField(max_length=255)
    A_zipcode = models.CharField(max_length=10)
    A_coustomers = models.ForeignKey(Coustomer, on_delete=models.CASCADE)

class Cart(models.Model):
    C_created_at = models.DateTimeField(auto_now_add=True)


class CartItem(models.Model):
    CI_cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    CI_product = models.ForeignKey(Product, on_delete=models.CASCADE)
    CI_quantity = models.PositiveSmallIntegerField()