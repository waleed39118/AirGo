from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    # Bookings
    path('bookings/', views.my_trips, name='my_trips'),
    path('bookings/create', views.BookingCreate.as_view(), name='booking_create'),
    path('bookings/<int:pk>/', views.BookingDetail.as_view(), name='booking_detail'),
    path('bookings/<int:pk>/update/', views.BookingUpdate.as_view(), name='booking_update'),
    path('bookings/<int:pk>/delete/', views.BookingDelete.as_view(), name='booking_delete'),

    # Profile
    path('profile/', views.profile, name='profile'),

    # Signup
    path('accounts/signup', views.signup, name='signup'),
]
