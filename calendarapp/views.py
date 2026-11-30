from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect

from django.contrib.auth.forms import UserCreationForm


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
