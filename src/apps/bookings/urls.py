from django.urls import path

from . import views

urlpatterns = [
    path("create", views.create_booking),
    path("list", views.list_bookings),
    path("delete", views.delete_booking),
]
