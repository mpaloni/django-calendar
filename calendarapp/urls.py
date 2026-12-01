from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("registration/", views.registration, name="registration"),
    path("calendars/", views.calendar_list, name="calendar_list"),
    path("calendars/<int:calendar_id>/", views.calendar_view, name="calendar_view"),
]