from django.db import models

class StaffProfile(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    date_hired = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'First_name{self.first_name} Last_name {self.last_name} Phone_number {self.phone_number}\
            Department {self.department} Position {self.position} '
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"