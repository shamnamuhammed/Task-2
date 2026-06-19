from rest_framework import serializers
from .models  import Student

class StudentSerializer(serializers.ModelSerializer):
    
   
    class Meta:
        model=Student
        fields= ['name','age','email']
        
    def validate_name(self,value):
        if not  value.strip():
            raise serializers.ValidationError('Name cannot be empty')
        return value
    
    def validate_email(self,value):
        if Student.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists .")
        return value