from django.db import models
from company.models import Company

# Create your models here.
class Employee(models.Model):

    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.CharField(max_length=100)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, elated_name='employee')
    