from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "status", "created_at", "assigned_to"]
        read_only_fields = ["id", "created_at", "assigned_to"]

    def create(self, validated_data):
        user = self.context["request"].user
        return Task.objects.create(assigned_to=user, **validated_data)
