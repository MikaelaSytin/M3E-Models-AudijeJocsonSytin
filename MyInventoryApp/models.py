from django.db import models

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    City = models.CharField(max_length=100)
    Country = models.CharField(max_length=100)
    Created_at = models.DateTimeField()

    def getName(self):
        return self.name
    
    def __str__(self):
        return f"{self.name} - {self.City}, {self.Country} created at: {self.Created_at}"
    
class WaterBottle(models.Model):
    SKU = models.CharField(max_length=100, unique=True)
    Brand = models.CharField(max_length=100)
    Cost = models.DecimalField(max_digits=10, decimal_places=2)
    Size = models.CharField(max_length=50)
    Mouth_size = models.CharField(max_length=50)
    Color = models.CharField(max_length=50)
    Supplied_by = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    Current_Quantity = models.IntegerField()

    def __str__(self):
        return f"{self.SKU}: {self.Brand}, {self.Mouth_size}, {self.Size}, {self.Color} supplied by {self.Supplied_by} supplied by {self.Supplied_by.name}, Cost: {self.Current_Quantity}"
