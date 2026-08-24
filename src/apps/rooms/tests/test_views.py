from decimal import Decimal

import pytest
from rest_framework import status
from rest_framework.test import APIClient

from apps.rooms.models import Room


@pytest.fixture
def client() -> APIClient:
    return APIClient()


@pytest.fixture
def room() -> Room:
    return Room.objects.create(
        description="Большой номер с видом на море",
        price=Decimal("5000.00"),
    )


@pytest.mark.django_db
def test_create_room(client: APIClient) -> None:
    response = client.post(
        "/rooms/create",
        {
            "description": "Большой номер",
            "price": "5000.00",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_201_CREATED

    room = Room.objects.get(description="Большой номер")

    assert response.data == {"room_id": room.id}
    assert room.price == Decimal("5000.00")


@pytest.mark.django_db
def test_create_room_without_description(client: APIClient) -> None:
    response = client.post(
        "/rooms/create",
        {
            "price": "5000.00",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "description" in response.data


@pytest.mark.django_db
def test_create_room_without_price(client: APIClient) -> None:
    response = client.post(
        "/rooms/create",
        {
            "description": "Большой номер",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "price" in response.data


@pytest.mark.django_db
def test_create_room_with_invalid_price(client: APIClient) -> None:
    response = client.post(
        "/rooms/create",
        {
            "description": "Большой номер",
            "price": "abc",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "price" in response.data


@pytest.mark.django_db
def test_list_rooms(client: APIClient) -> None:
    Room.objects.create(
        description="Дешёвый номер",
        price=Decimal("2000.00"),
    )
    Room.objects.create(
        description="Дорогой номер",
        price=Decimal("10000.00"),
    )

    response = client.get("/rooms/list")

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 2


@pytest.mark.django_db
def test_list_rooms_sort_by_price_ascending(client: APIClient) -> None:
    cheap = Room.objects.create(
        description="Дешёвый номер",
        price=Decimal("2000.00"),
    )
    expensive = Room.objects.create(
        description="Дорогой номер",
        price=Decimal("10000.00"),
    )

    response = client.get(
        "/rooms/list?sort=price&order=asc",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data[0]["room_id"] == cheap.id
    assert response.data[1]["room_id"] == expensive.id


@pytest.mark.django_db
def test_list_rooms_sort_by_price_descending(client: APIClient) -> None:
    cheap = Room.objects.create(
        description="Дешёвый номер",
        price=Decimal("2000.00"),
    )
    expensive = Room.objects.create(
        description="Дорогой номер",
        price=Decimal("10000.00"),
    )

    response = client.get(
        "/rooms/list?sort=price&order=desc",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data[0]["room_id"] == expensive.id
    assert response.data[1]["room_id"] == cheap.id


@pytest.mark.django_db
def test_list_rooms_sort_by_created_at_ascending(client: APIClient) -> None:
    first = Room.objects.create(
        description="Первый номер",
        price=Decimal("5000.00"),
    )
    second = Room.objects.create(
        description="Второй номер",
        price=Decimal("7000.00"),
    )

    response = client.get(
        "/rooms/list?sort=created_at&order=asc",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data[0]["room_id"] == first.id
    assert response.data[1]["room_id"] == second.id


@pytest.mark.django_db
def test_list_rooms_sort_by_created_at_descending(client: APIClient) -> None:
    first = Room.objects.create(
        description="Первый номер",
        price=Decimal("5000.00"),
    )
    second = Room.objects.create(
        description="Второй номер",
        price=Decimal("7000.00"),
    )

    response = client.get(
        "/rooms/list?sort=created_at&order=desc",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data[0]["room_id"] == second.id
    assert response.data[1]["room_id"] == first.id


@pytest.mark.django_db
def test_list_rooms_with_invalid_sort(client: APIClient) -> None:
    response = client.get(
        "/rooms/list?sort=unknown&order=asc",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "error" in response.data


@pytest.mark.django_db
def test_list_rooms_with_invalid_order(client: APIClient) -> None:
    response = client.get(
        "/rooms/list?sort=price&order=unknown",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "error" in response.data


@pytest.mark.django_db
def test_delete_room(client: APIClient, room: Room) -> None:
    response = client.delete(
        f"/rooms/delete?room_id={room.id}",
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data == {"message": "room deleted"}
    assert not Room.objects.filter(id=room.id).exists()


@pytest.mark.django_db
def test_delete_nonexistent_room(client: APIClient) -> None:
    response = client.delete(
        "/rooms/delete?room_id=999999",
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.data == {"error": "room not found"}


@pytest.mark.django_db
def test_delete_room_without_id(client: APIClient) -> None:
    response = client.delete("/rooms/delete")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "room_id is required"}


@pytest.mark.django_db
def test_delete_room_with_invalid_id(client: APIClient) -> None:
    response = client.delete(
        "/rooms/delete?room_id=abc",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "room_id must be an integer"}
