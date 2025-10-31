from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    price = models.IntegerField()
    stock = models.IntegerField()

    def __str__(self):
        return self.name
