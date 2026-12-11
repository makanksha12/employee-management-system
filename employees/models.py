from django.db import models

# Create your models here.

class Employee(models.Model):
    #Employee table. Stored in the MySQL table named 'employee'.

    emp_id = models.AutoField(primary_key=True)         # primary key, auto increases
    emp_name = models.CharField(max_length=100)         # employee name
    age = models.IntegerField()                         # employee age
    mobile_no = models.CharField(max_length=15, unique=True)  # no duplicates allowed
    email = models.EmailField(unique=True)                         # employee email with no duplicates allowed
    department = models.CharField(max_length=50)        # e.g. HR, IT, Sales
    created_at = models.DateTimeField(auto_now_add=True)  # filled automatically on creation

    class Meta:
        db_table = 'employee'  # custom table name

    def __str__(self):
        return f"{self.emp_id} - {self.emp_name}"
