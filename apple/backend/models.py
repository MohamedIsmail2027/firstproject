from django.db import models

# Create your models here.
class Car(models.Model):
    car_name=models.CharField(max_length=50)
    car_model=models.IntegerField()
    car_price=models.IntegerField()

    def __str__(self):
        return self.car_name
    
class Employee(models.Model):
    employee_name=models.CharField(max_length=50)
    employee_age=models.IntegerField()
    employee_designation=models.CharField(max_length=50)
    employee_salary=models.IntegerField()

    def __str__(self):
        return self.employee_name
    
    