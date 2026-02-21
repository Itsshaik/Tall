from django.db import models
from patients.models import Visit

class Medicine(models.Model):
    name = models.CharField(max_length=200)
    batch_number = models.CharField(max_length=50)
    expiry_date = models.DateField()
    stock_quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Prescription(models.Model):
    FREQ_CHOICES = (('OD', 'Once a day'), ('BD', 'Twice a day'), ('TID', 'Thrice a day'))
    ROUTE_CHOICES = (('Oral', 'Oral'), ('IV', 'Intravenous'), ('IM', 'Intramuscular'))
    visit = models.ForeignKey(Visit, on_delete=models.CASCADE, related_name='prescriptions')
    medicine = models.CharField(max_length=200)
    frequency = models.CharField(max_length=10, choices=FREQ_CHOICES)
    route = models.CharField(max_length=10, choices=ROUTE_CHOICES)
    duration_days = models.PositiveIntegerField()
    instructions = models.TextField(blank=True)
