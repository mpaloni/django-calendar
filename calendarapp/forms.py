from django.forms import ModelForm
from calendarapp.models import Calendar

class CalendarForm(ModelForm):
        class Meta:
            model = Calendar
            fields = ["headline", "description"]

