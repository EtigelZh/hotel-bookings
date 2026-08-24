from datetime import date

from django.db.models import QuerySet

from config import logger

from .models import Booking


def create_booking(
    room_id: int,
    date_start: date,
    date_end: date,
) -> Booking:
    booking = Booking.objects.create(
        room_id=room_id,
        date_start=date_start,
        date_end=date_end,
    )

    logger.bind(
        booking_id=booking.id,
        room_id=room_id,
        date_start=str(date_start),
        date_end=str(date_end),
    ).info("Booking created")

    return booking


def list_bookings(room_id: int) -> QuerySet[Booking]:
    logger.debug(
        "Listing bookings",
        room_id=room_id,
    )

    return Booking.objects.filter(
        room_id=room_id,
    ).order_by("date_start")


def delete_booking(booking_id: int) -> None:
    try:
        booking = Booking.objects.get(id=booking_id)
    except Booking.DoesNotExist:
        logger.warning(
            "Booking not found",
            booking_id=booking_id,
        )
        raise ValueError("booking not found") from None

    booking.delete()

    logger.bind(booking_id=booking_id).info("Booking deleted")
