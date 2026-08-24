from decimal import Decimal

import pytest

from apps.rooms import services
from apps.rooms.models import Room


@pytest.mark.django_db
def test_create_room_service() -> None:
    room = services.create_room(
        description="Большой номер",
        price=Decimal("5000.00"),
    )

    assert isinstance(room, Room)
    assert room.description == "Большой номер"
    assert room.price == Decimal("5000.00")


@pytest.mark.django_db
def test_list_rooms_service() -> None:
    cheap = Room.objects.create(
        description="Дешёвый",
        price=Decimal("2000.00"),
    )
    expensive = Room.objects.create(
        description="Дорогой",
        price=Decimal("10000.00"),
    )

    rooms = services.list_rooms(
        sort="price",
        order="asc",
    )

    rooms = list(rooms)

    assert rooms == [cheap, expensive]


@pytest.mark.django_db
def test_list_rooms_invalid_sort() -> None:
    with pytest.raises(ValueError, match="sort must be"):
        services.list_rooms(
            sort="unknown",
            order="asc",
        )


@pytest.mark.django_db
def test_list_rooms_invalid_order() -> None:
    with pytest.raises(ValueError, match="order must be"):
        services.list_rooms(
            sort="price",
            order="unknown",
        )


@pytest.mark.django_db
def test_delete_room_service() -> None:
    room = Room.objects.create(
        description="Номер",
        price=Decimal("5000.00"),
    )

    services.delete_room(room.id)

    assert not Room.objects.filter(id=room.id).exists()


@pytest.mark.django_db
def test_delete_nonexistent_room_service() -> None:
    with pytest.raises(ValueError, match="room not found"):
        services.delete_room(999999)
