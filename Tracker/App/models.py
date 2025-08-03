# models.py

from django.db import models

class FoodItem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.FloatField(default=1)
    calories = models.FloatField(default=0)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.calories:.1f} kcal"
