from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from . import services
from .serializers import (
    BookingCreateSerializer,
    BookingDeleteQuerySerializer,
    BookingListQuerySerializer,
    BookingListSerializer,
)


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
    serializer = BookingListQuerySerializer(
        data=request.query_params,
    )
    serializer.is_valid(raise_exception=True)

    bookings = services.list_bookings(
        room_id=serializer.validated_data["room_id"],
    )

    return Response(
        BookingListSerializer(
            bookings,
            many=True,
        ).data,
    )


@api_view(["DELETE"])
def delete_booking(request):
    serializer = BookingDeleteQuerySerializer(
        data=request.query_params,
    )
    serializer.is_valid(raise_exception=True)

    try:
        services.delete_booking(
            booking_id=serializer.validated_data["booking_id"],
        )
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_404_NOT_FOUND,
        )

    return Response(
        {"message": "booking deleted"},
        status=status.HTTP_200_OK,
    )
