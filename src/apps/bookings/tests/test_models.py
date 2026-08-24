from datetime import date
from decimal import Decimal

import pytest

from apps.bookings.models import Booking
from apps.rooms.models import Room


@pytest.fixture
def room() -> Room:
    return Room.objects.create(
        description="Большой номер",
        price=Decimal("5000.00"),
    )


@pytest.mark.django_db
def test_create_booking_model(room: Room) -> None:
    booking = Booking.objects.create(
        room=room,
        date_start=date(2026, 8, 30),
        date_end=date(2026, 9, 2),
    )

    assert booking.id is not None
    assert booking.room == room
    assert booking.date_start == date(2026, 8, 30)
    assert booking.date_end == date(2026, 9, 2)
    assert booking.created_at is not None


@pytest.mark.django_db
def test_delete_room_deletes_bookings(room: Room) -> None:
    booking = Booking.objects.create(
        room=room,
        date_start=date(2026, 8, 30),
        date_end=date(2026, 9, 2),
    )

    room.delete()

    assert not Booking.objects.filter(id=booking.id).exists()
