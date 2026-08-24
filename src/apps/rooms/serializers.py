from rest_framework import serializers

from .models import Room


class RoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["description", "price"]


class RoomListSerializer(serializers.ModelSerializer):
    room_id = serializers.IntegerField(source="id", read_only=True)

    class Meta:
        model = Room
        fields = ["room_id", "description", "price", "created_at"]
