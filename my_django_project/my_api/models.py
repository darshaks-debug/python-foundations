from django.db import models

class DjangoExpense(models.Model):
    description = models.CharField(max_length=255)
    amount = models.FloatField()

    def __str__(self):
        return f"{self.description} - ₹{self.amount}"