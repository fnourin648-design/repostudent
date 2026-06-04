from rest_framework import serializers
from .models import Vehicle, student

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = ['id', 'name', 'model', 'year']

class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = student
        fields = ['name', 'age', 'grade']