from datetime import date

from .models import Booking


def create_booking(
    room_id: int,
    date_start: date,
    date_end: date,
) -> Booking:
    return Booking.objects.create(
        room_id=room_id,
        date_start=date_start,
        date_end=date_end,
    )


def list_bookings(room_id: int):
    return Booking.objects.filter(
        room_id=room_id,
    ).order_by("date_start")


def delete_booking(booking_id: int) -> None:
    try:
        booking = Booking.objects.get(id=booking_id)
    except Booking.DoesNotExist:
        raise ValueError("booking not found") from None

    booking.delete()
