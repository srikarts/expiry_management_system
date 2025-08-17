from django.db import models
from django.utils import timezone

class Product(models.Model):
    name = models.CharField(max_length=255, primary_key=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
        return self.name
    
class ProductBatch(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    arr_date = models.DateField()
    expiry_date = models.DateField()           #Left the price that is to be depicted in product batch
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)  # Purchase price per unit
    added_on = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.product.name} - Batch #{self.id}"
    
class Sale(models.Model):
    batch = models.ForeignKey(ProductBatch, on_delete=models.CASCADE)
    quantity_sold = models.PositiveIntegerField()
    sold_on = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Sale of {self.quantity_sold} from Batch {self.batch.id}"
    
    
    
    