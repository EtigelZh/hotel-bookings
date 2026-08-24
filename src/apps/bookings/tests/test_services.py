from datetime import date
from decimal import Decimal

import pytest

from apps.bookings import services
from apps.bookings.models import Booking
from apps.rooms.models import Room


@pytest.fixture
def room() -> Room:
    return Room.objects.create(
        description="Большой номер",
        price=Decimal("5000.00"),
    )


@pytest.mark.django_db
def test_create_booking_service(room: Room) -> None:
    booking = services.create_booking(
        room_id=room.id,
        date_start=date(2026, 8, 30),
        date_end=date(2026, 9, 2),
    )

    assert isinstance(booking, Booking)
    assert booking.room_id == room.id
    assert booking.date_start == date(2026, 8, 30)
    assert booking.date_end == date(2026, 9, 2)


@pytest.mark.django_db
def test_list_bookings_service(room: Room) -> None:
    second = Booking.objects.create(
        room=room,
        date_start=date(2026, 9, 10),
        date_end=date(2026, 9, 12),
    )
    first = Booking.objects.create(
        room=room,
        date_start=date(2026, 8, 30),
        date_end=date(2026, 9, 2),
    )

    bookings = list(services.list_bookings(room.id))

    assert bookings == [first, second]


@pytest.mark.django_db
def test_list_bookings_service_for_empty_room(room: Room) -> None:
    bookings = list(services.list_bookings(room.id))

    assert bookings == []


@pytest.mark.django_db
def test_delete_booking_service(room: Room) -> None:
    booking = Booking.objects.create(
        room=room,
        date_start=date(2026, 8, 30),
        date_end=date(2026, 9, 2),
    )

    services.delete_booking(booking.id)

    assert not Booking.objects.filter(id=booking.id).exists()


@pytest.mark.django_db
def test_delete_nonexistent_booking_service() -> None:
    with pytest.raises(ValueError, match="booking not found"):
        services.delete_booking(999999)
