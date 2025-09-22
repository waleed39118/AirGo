from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

# AirGo Booking model
class Booking(models.Model):
  source_country = models.CharField(max_length=100)
  source_city = models.CharField(max_length=100)
  destination_country = models.CharField(max_length=100)
  destination_city = models.CharField(max_length=100)
  start_date = models.DateField()
  end_date = models.DateField()
  status = models.CharField(max_length=20, default='Booked')
  user = models.ForeignKey(User, on_delete=models.CASCADE)

  def __str__(self):
    return f"{self.source_city}, {self.source_country} -> {self.destination_city}, {self.destination_country} ({self.start_date} to {self.end_date})"

  def get_absolute_url(self):
    return reverse('booking_detail', kwargs={'pk': self.id})
