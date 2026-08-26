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


class RoomListQuerySerializer(serializers.Serializer):
    sort = serializers.ChoiceField(
        choices=["price", "created_at"],
        required=False,
        default="created_at",
    )
    order = serializers.ChoiceField(
        choices=["asc", "desc"],
        required=False,
        default="asc",
    )


class RoomDeleteQuerySerializer(serializers.Serializer):
    room_id = serializers.IntegerField()
