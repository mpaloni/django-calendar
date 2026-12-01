from django.forms import ModelForm
from calendarapp.models import Calendar, Event

class CalendarForm(ModelForm):
        class Meta:
            model = Calendar
            fields = ["headline", "description"]

class EventForm(ModelForm):
        class Meta:
            model = Event
            fields = ["headline", "description", "start_date", "end_date", "private"]
