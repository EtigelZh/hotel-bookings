from decimal import Decimal

import pytest
from rest_framework import status
from rest_framework.test import APIClient

from apps.bookings.models import Booking
from apps.rooms.models import Room


@pytest.fixture
def client() -> APIClient:
    return APIClient()


@pytest.fixture
def room() -> Room:
    return Room.objects.create(
        description="Большой номер",
        price=Decimal("5000.00"),
    )


@pytest.fixture
def booking(room: Room) -> Booking:
    return Booking.objects.create(
        room=room,
        date_start="2026-08-30",
        date_end="2026-09-02",
    )


@pytest.mark.django_db
def test_create_booking(client: APIClient, room: Room) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": room.id,
            "date_start": "2026-08-30",
            "date_end": "2026-09-02",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_201_CREATED

    booking = Booking.objects.get(id=response.data["booking_id"])

    assert booking.room_id == room.id
    assert booking.date_start.isoformat() == "2026-08-30"
    assert booking.date_end.isoformat() == "2026-09-02"


@pytest.mark.django_db
def test_create_booking_with_nonexistent_room(
    client: APIClient,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": 999999,
            "date_start": "2026-08-30",
            "date_end": "2026-09-02",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "room_id" in response.data


@pytest.mark.django_db
def test_create_booking_with_invalid_start_date(
    client: APIClient,
    room: Room,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": room.id,
            "date_start": "2026-02-30",
            "date_end": "2026-03-02",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "date_start" in response.data


@pytest.mark.django_db
def test_create_booking_with_invalid_end_date(
    client: APIClient,
    room: Room,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": room.id,
            "date_start": "2026-02-28",
            "date_end": "2026-02-30",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "date_end" in response.data


@pytest.mark.django_db
def test_create_booking_with_invalid_date_order(
    client: APIClient,
    room: Room,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": room.id,
            "date_start": "2026-09-02",
            "date_end": "2026-08-30",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "date_end" in response.data


@pytest.mark.django_db
def test_create_booking_without_room_id(
    client: APIClient,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "date_start": "2026-08-30",
            "date_end": "2026-09-02",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "room_id" in response.data


@pytest.mark.django_db
def test_create_booking_without_dates(
    client: APIClient,
    room: Room,
) -> None:
    response = client.post(
        "/bookings/create",
        {
            "room_id": room.id,
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "date_start" in response.data
    assert "date_end" in response.data


@pytest.mark.django_db
def test_list_bookings(
    client: APIClient,
    room: Room,
    booking: Booking,
) -> None:
    response = client.get(
        f"/bookings/list?room_id={room.id}",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data == [
        {
            "booking_id": booking.id,
            "date_start": "2026-08-30",
            "date_end": "2026-09-02",
        }
    ]


@pytest.mark.django_db
def test_list_bookings_sorted_by_date_start(
    client: APIClient,
    room: Room,
) -> None:
    second = Booking.objects.create(
        room=room,
        date_start="2026-09-10",
        date_end="2026-09-12",
    )
    first = Booking.objects.create(
        room=room,
        date_start="2026-08-20",
        date_end="2026-08-25",
    )

    response = client.get(
        f"/bookings/list?room_id={room.id}",
    )

    assert response.status_code == status.HTTP_200_OK
    assert [item["booking_id"] for item in response.data] == [
        first.id,
        second.id,
    ]


@pytest.mark.django_db
def test_list_bookings_for_room_without_bookings(
    client: APIClient,
    room: Room,
) -> None:
    response = client.get(
        f"/bookings/list?room_id={room.id}",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data == []


@pytest.mark.django_db
def test_list_bookings_without_room_id(
    client: APIClient,
) -> None:
    response = client.get("/bookings/list")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "room_id is required"}


@pytest.mark.django_db
def test_list_bookings_with_invalid_room_id(
    client: APIClient,
) -> None:
    response = client.get(
        "/bookings/list?room_id=abc",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "room_id must be an integer"}


@pytest.mark.django_db
def test_delete_booking(
    client: APIClient,
    booking: Booking,
) -> None:
    response = client.delete(
        f"/bookings/delete?booking_id={booking.id}",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data == {"message": "booking deleted"}
    assert not Booking.objects.filter(id=booking.id).exists()


@pytest.mark.django_db
def test_delete_nonexistent_booking(
    client: APIClient,
) -> None:
    response = client.delete(
        "/bookings/delete?booking_id=999999",
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.data == {"error": "booking not found"}


@pytest.mark.django_db
def test_delete_booking_without_id(
    client: APIClient,
) -> None:
    response = client.delete("/bookings/delete")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "booking_id is required"}


@pytest.mark.django_db
def test_delete_booking_with_invalid_id(
    client: APIClient,
) -> None:
    response = client.delete(
        "/bookings/delete?booking_id=abc",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "booking_id must be an integer"}
