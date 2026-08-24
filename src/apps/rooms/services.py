from decimal import Decimal

from .models import Room


def create_room(description: str, price: Decimal) -> Room:
    return Room.objects.create(
        description=description,
        price=price,
    )


def list_rooms(sort: str, order: str):
    allowed_sorts = {
        "price": "price",
        "created_at": "created_at",
    }

    if sort not in allowed_sorts:
        raise ValueError("sort must be 'price' or 'created_at'")

    if order not in {"asc", "desc"}:
        raise ValueError("order must be 'asc' or 'desc'")

    field = allowed_sorts[sort]

    if order == "desc":
        field = f"-{field}"

    return Room.objects.order_by(field)


def delete_room(room_id: int) -> None:
    try:
        room = Room.objects.get(id=room_id)
    except Room.DoesNotExist:
        raise ValueError("room not found") from None

    room.delete()
