from django.db import models

class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(decimal_places=2,max_digits=10)
    discount_price=models.DecimalField(decimal_places=2,max_digits=10,blank=True,null=True)
    desc=models.TextField()
    quantity=models.PositiveIntegerField(null=True,blank=True)

    def __str__(self):
        return self.name