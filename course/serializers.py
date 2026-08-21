from rest_framework import serializers
from .models import students

class StudentSerializer(serializers.ModelSerializer):
    first_name = serializers.Charfield(max_length=200, required=True)
    last_name = serializers.Charfield(max_length =200, required=True)
    address = serializers.Charfield(max_length = 200, required=True)
    roll_number = serializers.IntegerField()
    mobile = serializers.Charfield(max_length = 10, required=True)


    class Meta:
        model = Students
        fields = ('__all__')