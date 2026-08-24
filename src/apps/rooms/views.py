from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from . import services
from .serializers import RoomCreateSerializer, RoomListSerializer


@api_view(["POST"])
def create_room(request):
    serializer = RoomCreateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    room = services.create_room(
        description=serializer.validated_data["description"],
        price=serializer.validated_data["price"],
    )

    return Response(
        {"room_id": room.id},
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def list_rooms(request):
    sort = request.query_params.get("sort", "created_at")
    order = request.query_params.get("order", "asc")

    try:
        rooms = services.list_rooms(
            sort=sort,
            order=order,
        )
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_400_BAD_REQUEST,
        )

    serializer = RoomListSerializer(rooms, many=True)

    return Response(serializer.data)


@api_view(["DELETE"])
def delete_room(request):
    room_id = request.query_params.get("room_id")

    if not room_id:
        return Response(
            {"error": "room_id is required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        room_id = int(room_id)
    except ValueError:
        return Response(
            {"error": "room_id must be an integer"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        services.delete_room(room_id)
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_404_NOT_FOUND,
        )

    return Response(
        {"message": "room deleted"},
        status=status.HTTP_200_OK,
    )
