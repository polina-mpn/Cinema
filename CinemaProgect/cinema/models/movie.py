from django.db import models


class Movie(models.Model):
    name = models.CharField(max_length=255)
    year = models.PositiveSmallIntegerField()
    poster= models.ImageField(upload_to="posters/", blank=True, null=True)

    genres = models.ManyToManyField("cinema.Genre")
    actors = models.ManyToManyField("cinema.Actor")
    directors = models.ManyToManyField("cinema.Director")

    def __str__(self):
        return self.name