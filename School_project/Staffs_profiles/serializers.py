from rest_framework import serializers
from .models import StaffProfile

class StaffProfileSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()

    class Meta:
        model = StaffProfile
        fields = [
            'id',
            'full_name',
            'first_name',
            'last_name',
            'phone_number',
            'gender',
            'position',
            'department',
        ]
        read_only_fields = ['id']
    def validate_phone_number(self, value):
            if not str(value).isdigit():
                raise serializers.ValidationError("Phone number must contain only digits.")
            return value
    
    def validate_department(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Department must contain only alphabetic characters.")
        return value
    