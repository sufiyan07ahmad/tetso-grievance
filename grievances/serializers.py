# grievances/serializers.py
from rest_framework import serializers
from .models import Grievance

class GrievanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grievance
        fields = '__all__'
        read_only_fields = ('ticket_id', 'status', 'created_at', 'updated_at')