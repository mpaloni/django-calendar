from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("registration/", views.registration, name="registration"),
    path("calendars/", views.calendar_list, name="calendar_list"),
]