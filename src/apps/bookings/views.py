from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from . import services
from .serializers import BookingCreateSerializer, BookingListSerializer


@api_view(["POST"])
def create_booking(request):
    serializer = BookingCreateSerializer(data=request.data)

    serializer.is_valid(raise_exception=True)

    booking = services.create_booking(
        room_id=serializer.validated_data["room"].id,
        date_start=serializer.validated_data["date_start"],
        date_end=serializer.validated_data["date_end"],
    )

    return Response(
        {"booking_id": booking.id},
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def list_bookings(request):
    room_id = request.query_params.get("room_id")

    if not room_id:
        return Response(
            {"error": "room_id is required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        room_id = int(room_id)
    except ValueError:
        return Response(
            {"error": "room_id must be an integer"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    bookings = services.list_bookings(room_id)

    serializer = BookingListSerializer(
        bookings,
        many=True,
    )

    return Response(serializer.data)


@api_view(["DELETE"])
def delete_booking(request):
    booking_id = request.query_params.get("booking_id")

    if not booking_id:
        return Response(
            {"error": "booking_id is required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        booking_id = int(booking_id)
    except ValueError:
        return Response(
            {"error": "booking_id must be an integer"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        services.delete_booking(booking_id)
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_404_NOT_FOUND,
        )

    return Response(
        {"message": "booking deleted"},
        status=status.HTTP_200_OK,
    )
