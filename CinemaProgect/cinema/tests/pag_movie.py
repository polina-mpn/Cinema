from django.test import TestCase
from django.urls import reverse
from cinema.models import Movie, Genre



class MoviePaginationTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        genre = Genre.objects.create(name="comedy")

        for i in range(25):
            movie = Movie.objects.create(name=f"Movie {i}", year=2000 + i)
            movie.genres.add(genre)

    def test_first_page_contains_10_movies(self):
        response = self.client.get(reverse("movie-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["movies"]), 10)

    def test_second_page_contains_10_movies(self):
        response = self.client.get(reverse("movie-list") + "?page=2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["movies"]), 10)

    def test_third_page_contains_remaining_movies(self):
        response = self.client.get(reverse("movie-list") + "?page=3")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["movies"]), 5)

    def test_invalid_page_number_shows_last_page(self):
        response = self.client.get(reverse("movie-list") + "?page=999")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["movies"]), 5)
