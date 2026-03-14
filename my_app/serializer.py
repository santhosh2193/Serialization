from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

    # def validate_Phn_Num(self,Number):
    #     if len(Number)!=10:
    #         raise serializers.ValidationError("Phone Number should be consists of 10 Numbers")
    #     return Number
    
    def validate(self,data):
        if data['Phn_Num'] != 10:
            raise serializers.ValidationError("Phone Number should be consists of 10 Numbers")
        if data["Location"] == "Australia":
            raise serializers.ValidationError("No Eligible...")
        return data