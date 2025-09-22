from django import forms
from django.contrib.auth.models import User
from django.forms import DateInput
from django.core.exceptions import ValidationError
from datetime import date
from .models import Booking

class ProfileForm(forms.ModelForm):
  class Meta:
    model = User
    fields = ['first_name', 'last_name']

class BookingForm(forms.ModelForm):
  class Meta:
    model = Booking
    fields = ['source_country','source_city','destination_country','destination_city','start_date','end_date']
    widgets = {
      'start_date': DateInput(attrs={'type': 'date'}),
      'end_date': DateInput(attrs={'type': 'date'}),
    }

  def clean(self):
    cleaned = super().clean()
    start = cleaned.get('start_date')
    end = cleaned.get('end_date')
    today = date.today()
    if start and start < today:
      raise ValidationError({'start_date': 'Start date cannot be in the past.'})
    if start and end and end <= start:
      raise ValidationError({'end_date': 'End date must be after the start date.'})
    return cleaned
