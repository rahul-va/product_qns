from django.db import models

# Create your models here.
from django.db import models
from django.db.models.signals import post_delete


class Product(models.Model):

    CATEGORY_CHOICES = (
        ("clothing", "Clothing"),
        ("books", "Books"),
        ("groceries", "Groceries"),
        ("others", "Others"),
    )

    product_name = models.CharField(max_length=200)

    product_code = models.CharField(max_length=50, unique=True)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock_quantity = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name

    class Meta:
        ordering = ["-created_at"]


def print_product_deleted(sender,instance,**kwargs):
    print("product with code: ", instance.product_code,  " deleted!!!!")

post_delete.connect(print_product_deleted,sender=Product)