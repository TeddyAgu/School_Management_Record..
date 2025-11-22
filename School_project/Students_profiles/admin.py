from django.contrib import admin
from .models import StudentProfile   

@admin.register(StudentProfile)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name','last_name', 'phone_number', 'level', 'enrollment_date']
    list_filter = ['level', 'enrollment_date']
    search_fields = ['first_name','last_name', 'phone_number']
    ordering = ['last_name', 'first_name']
# Register your models here.
