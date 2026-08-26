from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from . import services
from .serializers import (
    RoomCreateSerializer,
    RoomDeleteQuerySerializer,
    RoomListQuerySerializer,
    RoomListSerializer,
)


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
    serializer = RoomListQuerySerializer(
        data=request.query_params,
    )
    serializer.is_valid(raise_exception=True)

    rooms = services.list_rooms(
        sort=serializer.validated_data["sort"],
        order=serializer.validated_data["order"],
    )

    return Response(
        RoomListSerializer(rooms, many=True).data,
    )


@api_view(["DELETE"])
def delete_room(request):
    serializer = RoomDeleteQuerySerializer(
        data=request.query_params,
    )
    serializer.is_valid(raise_exception=True)

    try:
        services.delete_room(
            room_id=serializer.validated_data["room_id"],
        )
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_404_NOT_FOUND,
        )

    return Response(
        {"message": "room deleted"},
        status=status.HTTP_200_OK,
    )
