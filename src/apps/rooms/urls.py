from django.urls import path

from . import views

urlpatterns = [
    path("create", views.create_room),
    path("list", views.list_rooms),
    path("delete", views.delete_room),
]
