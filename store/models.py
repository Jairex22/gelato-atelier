from django.db import models
class Order(models.Model):
    order_number=models.CharField(max_length=40,unique=True)
    customer=models.JSONField()
    items=models.JSONField()
    total=models.DecimalField(max_digits=12,decimal_places=2)
    notes=models.TextField(blank=True)
    status=models.CharField(max_length=30,default="pending")
    created_at=models.DateTimeField(auto_now_add=True)
