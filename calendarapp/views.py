from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from .forms import CalendarForm, EventForm
from .models import Calendar, Event


def index(request):
    return render(request, "home.html")


def registration(request):
    # if this is a POST request we need to process the form data
    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = UserCreationForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # process the data in form.cleaned_data as required
            # ...
            form.save()
            # redirect to a new URL:
            return HttpResponseRedirect("/accounts/login")

    # if a GET (or any other method) we'll create a blank form
    else:
        form = UserCreationForm()

    return render(request, "registration/registration.html", {"form": form})


@login_required
def calendar_list(request):
    # if this is a POST request we need to process the form data
    if request.method == "POST":
        calendar = CalendarForm(request.POST)
        if calendar.is_valid():
            new_calendar = calendar.save(commit=False)
            new_calendar.owner = request.user
            new_calendar.save()
            return redirect("calendar_list")
        else:
            return render(
                request,
                "calendar_list.html",
                {
                    "form": calendar,
                    "calendar_list": Calendar.objects.filter(owner=request.user),
                },
            )
    else:
        calendar = CalendarForm()
        return render(
            request,
            "calendar_list.html",
            {
                "form": calendar,
                "calendar_list": Calendar.objects.filter(owner=request.user),
            },
        )


@login_required
def calendar_view(request, calendar_id):
    calendar = get_object_or_404(Calendar, owner=request.user, id=calendar_id)
    if request.method == "POST":
        event = EventForm(request.POST)
        if event.is_valid():
            new_event = event.save(commit=False)
            new_event.owner = request.user
            new_event.calendar = calendar
            new_event.save()
            return redirect("calendar_view", calendar_id=calendar_id)
        else:
            return render(
                request,
                "calendar_view.html",
                {
                    "form": event,
                    "calendar": calendar,
                    "event_list": Event.objects.filter(
                        owner=request.user,
                        calendar=calendar,
                    ),
                },
            )
    else:
        event = EventForm()
        return render(
            request,
            "calendar_view.html",
            {
                "form": event,
                "calendar": calendar,
                "event_list": Event.objects.filter(
                    owner=request.user,
                    calendar=calendar,
                ),
            },
        )
