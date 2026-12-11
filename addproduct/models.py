from django.db import models


# Create your models here.
class AddInventory (models.Model):
    product_id = models.CharField(max_length = 50)
    product_name = models.CharField(max_length = 100)
    product_category = models.CharField(max_length = 50)
    product_img = models.ImageField(upload_to='products_images/', blank=True, null=True)
    product_description = models.TextField(max_length=200)
    product_price = models.IntegerField()
    product_quantity = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta ():
        db_table = 'products'
        ordering = ['-created_at']



