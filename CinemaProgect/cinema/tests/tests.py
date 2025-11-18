from django.test import TestCase
from django.utils import timezone
from decimal import Decimal
from cinema.models import Actor, Director, Genre, Movie, Schedule

class CastPersonTestCase(TestCase):
    def setUp(self):
        self.actor = Actor.objects.create(name="Tom Hanks", dob="1956-07-09", rewards="Oscar")
        self.director = Director.objects.create(name="Steven Spielberg", dob="1946-12-18")

    def test_actor_str(self):
        self.assertEqual(str(self.actor), "Tom Hanks")

    def test_director_str(self):
        self.assertEqual(str(self.director), "Steven Spielberg")

class GenreTestCase(TestCase):
    def setUp(self):
        self.genre = Genre.objects.create(name=Genre.GenreNameChoices.COMEDY)

    def test_genre_str(self):
        self.assertEqual(str(self.genre), "comedy")

class MovieTestCase(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(name="Forrest Gump", year=1994)
        self.actor = Actor.objects.create(name="Tom Hanks", dob="1956-07-09", rewards="Oscar")
        self.director = Director.objects.create(name="Robert Zemeckis", dob="1951-05-14")
        self.genre = Genre.objects.create(name=Genre.GenreNameChoices.COMEDY)

        # добавляем связи
        self.movie.actors.add(self.actor)
        self.movie.directors.add(self.director)
        self.movie.genres.add(self.genre)

    def test_movie_str(self):
        self.assertEqual(str(self.movie), "Forrest Gump")

    def test_movie_relations(self):
        self.assertIn(self.actor, self.movie.actors.all())
        self.assertIn(self.director, self.movie.directors.all())
        self.assertIn(self.genre, self.movie.genres.all())

class ScheduleTestCase(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(name="Forrest Gump", year=1994)
        self.schedule = Schedule.objects.create(
            movie_start=timezone.now(),
            movie=self.movie,
            price=Decimal("10.50")
        )

    def test_schedule_str_and_fields(self):
        self.assertEqual(self.schedule.movie, self.movie)
        self.assertEqual(self.schedule.price, Decimal("10.50"))

