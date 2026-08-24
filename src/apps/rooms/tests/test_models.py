from decimal import Decimal

import pytest

from apps.rooms.models import Room


@pytest.mark.django_db
def test_create_room_model() -> None:
    room = Room.objects.create(
        description="Номер",
        price=Decimal("5000.00"),
    )

    assert room.id is not None
    assert room.description == "Номер"
    assert room.price == Decimal("5000.00")
    assert room.created_at is not None
