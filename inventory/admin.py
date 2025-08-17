from django.contrib import admin
from .models import Product,ProductBatch,Sale
# Register your models here.

admin.site.register(Product)
admin.site.register(ProductBatch)
admin.site.register(Sale)
