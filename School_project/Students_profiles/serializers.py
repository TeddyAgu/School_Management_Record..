from rest_framework import serializers
from .models import StudentProfile

class StudentProfileSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()

    class Meta:
        model = StudentProfile
        fields = [
            'id',
            'full_name',
            'first_name',
            'last_name',
            'date_of_birth',
            'phone_number',
            'level',
            'gender',
            'address',
            'enrollment_date',   
        ]

        read_only_fields = ['id','enrollment_date']

    def validate_phone_number(self, value):
            if not str(value).isdigit():
                raise serializers.ValidationError("Phone number must contain only digits.")
            return value

    def validate_level(self, value):
        if value is not None and not (1 <= value <= 7):
            raise serializers.ValidationError("Level must be between 1 and 7.")
        return value
        
        