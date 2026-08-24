from decimal import Decimal

from django.db.models import QuerySet

from config import logger

from .models import Room


def create_room(description: str, price: Decimal) -> Room:
    room = Room.objects.create(
        description=description,
        price=price,
    )

    logger.bind(
        room_id=room.id,
        price=str(room.price),
    ).info("Room created")

    return room


def list_rooms(sort: str, order: str) -> QuerySet[Room]:
    allowed_sorts = {
        "price": "price",
        "created_at": "created_at",
    }

    if sort not in allowed_sorts:
        logger.warning(
            "Invalid rooms sort",
            sort=sort,
            order=order,
        )
        raise ValueError("sort must be 'price' or 'created_at'")

    if order not in {"asc", "desc"}:
        logger.warning(
            "Invalid rooms order",
            sort=sort,
            order=order,
        )
        raise ValueError("order must be 'asc' or 'desc'")

    field = allowed_sorts[sort]

    if order == "desc":
        field = f"-{field}"

    logger.debug(
        "Listing rooms",
        sort=sort,
        order=order,
    )

    return Room.objects.order_by(field)


def delete_room(room_id: int) -> None:
    try:
        room = Room.objects.get(id=room_id)
    except Room.DoesNotExist:
        logger.warning(
            "Room not found",
            room_id=room_id,
        )
        raise ValueError("room not found") from None

    room.delete()

    logger.bind(room_id=room_id).info("Room deleted")
