from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class StudentProfile(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    phone_number = models.CharField(max_length=15)
    level = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(7)])
    gender = models.CharField(max_length=10)
    address = models.TextField(max_length=100)
    enrollment_date = models.DateField(auto_now_add=True)


    class Meta:
        db_table = 'student_profiles'
        ordering = ['last_name', 'first_name']

    def __str__(self):
       return f"First_name {self.first_name} Last_name {self.last_name}\
        DOB {self.date_of_birth} Phone_number {self.phone_number} Gender {self.gender}\
        Address {self.address} Enrollment_date {self.enrollment_date}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
