from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import DetailView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from .models import Booking
from .forms import ProfileForm, BookingForm

# Home & About

def home(request):
  return render(request, 'home.html')

def about(request):
  return render(request, 'about.html')

# Auth

def signup(request):
  error_message=''
  if request.method == 'POST':
    form = UserCreationForm(request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)
      return redirect('my_trips')
    else:
      error_message = 'Invalid signup - Please try again later'
  form = UserCreationForm()
  context = {'form': form, 'error_message': error_message}
  return render(request, 'registration/signup.html', context)

@login_required
def profile(request):
  user: User = request.user
  is_edit = request.GET.get('edit') == '1' or request.method == 'POST'
  if request.method == 'POST':
    form = ProfileForm(request.POST, instance=user)
    if form.is_valid():
      form.save()
      return redirect('profile')
  else:
    form = ProfileForm(instance=user)
  bookings_count = Booking.objects.filter(user=user).count()
  ctx = {
    'form': form,
    'is_edit': is_edit,
    'user_obj': user,
    'bookings_count': bookings_count,
  }
  return render(request, 'profile.html', ctx)

# Bookings

class BookingCreate(LoginRequiredMixin, CreateView):
  model = Booking
  form_class = BookingForm
  def form_valid(self, form):
    form.instance.user = self.request.user
    return super().form_valid(form)

class BookingUpdate(LoginRequiredMixin, UpdateView):
  model = Booking
  form_class = BookingForm

class BookingDelete(LoginRequiredMixin, DeleteView):
  model = Booking
  success_url = '/bookings/'

class BookingDetail(LoginRequiredMixin, DetailView):
  model = Booking

@login_required
def my_trips(request):
  bookings = Booking.objects.filter(user=request.user).order_by('-start_date')
  return render(request, 'bookings/index.html', {'bookings': bookings})


