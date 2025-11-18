from django.urls import path
from .views import MovieListView, ScheduleListView

urlpatterns = [
    path("movies/", MovieListView.as_view(), name="movie-list"),
    path("schedule/", ScheduleListView.as_view(), name="schedule-list"),
]