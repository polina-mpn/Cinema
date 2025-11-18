from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from cinema.models import Schedule, Movie, Genre
from django.urls import reverse


class SchedulePaginationTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        genre = Genre.objects.create(name="comedy")

        movie = Movie.objects.create(name="Test Movie", year=2020)
        movie.genres.add(genre)

        for i in range(23):
            Schedule.objects.create(
                movie=movie,
                movie_start=timezone.now() + timedelta(days=i),
                price=10
            )

    def test_first_page_has_10_items(self):
        response = self.client.get(reverse("schedule-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["sessions"]), 10)

    def test_second_page_has_10_items(self):
        response = self.client.get(reverse("schedule-list") + "?page=2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["sessions"]), 10)

    def test_last_page_has_remaining_items(self):
        response = self.client.get(reverse("schedule-list") + "?page=3")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["sessions"]), 3)

    def test_page_out_of_range_returns_last_page(self):
        response = self.client.get(reverse("schedule-list") + "?page=999")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["sessions"]), 3)
