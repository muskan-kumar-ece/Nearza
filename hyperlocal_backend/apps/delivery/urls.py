from django.urls import path
from .views import AvailableJobsView, AcceptJobView, UpdateLocationView

urlpatterns = [
    path('available/', AvailableJobsView.as_view()),
    path('accept/<int:pk>/', AcceptJobView.as_view()),
    path('update-location/<int:pk>/', UpdateLocationView.as_view()),
]
