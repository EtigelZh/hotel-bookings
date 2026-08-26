from rest_framework import serializers

from apps.rooms.models import Room

from .models import Booking


class BookingCreateSerializer(serializers.ModelSerializer):
    room_id = serializers.PrimaryKeyRelatedField(
        source="room",
        queryset=Room.objects.all(),
        write_only=True,
    )

    class Meta:
        model = Booking
        fields = ["room_id", "date_start", "date_end"]

    def validate(self, attrs):
        if attrs["date_start"] > attrs["date_end"]:
            raise serializers.ValidationError(
                {"date_end": ("date_end must be greater than or equal to date_start")}
            )

        return attrs


class BookingListQuerySerializer(serializers.Serializer):
    room_id = serializers.IntegerField()


class BookingDeleteQuerySerializer(serializers.Serializer):
    booking_id = serializers.IntegerField()


class BookingListSerializer(serializers.ModelSerializer):
    booking_id = serializers.IntegerField(source="id", read_only=True)

    class Meta:
        model = Booking
        fields = ["booking_id", "date_start", "date_end"]
