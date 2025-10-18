from django.urls import path
from . import views

urlpatterns = [
    path('me', views.ProfileListView.as_view(), name='profile_endpoint'),
]