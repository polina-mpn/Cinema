from django.views.generic import ListView
from django.utils import timezone
from django.db.models import Prefetch, Q
from datetime import datetime
from .models import Movie, Genre, Actor, Director, Schedule
from django.shortcuts import render

class MovieListView(ListView):
    model = Movie
    template_name = "cinema/movie_list.html"
    context_object_name = "movies"
    paginate_by = 10

    def get_queryset(self):
        qs = (
            Movie.objects
            .all()
            .prefetch_related(
                "genres",
                Prefetch("actors", queryset=Actor.objects.only("id", "name")),
                Prefetch("directors", queryset=Director.objects.only("id", "name")),
            )
            .order_by("-year", "name")
        )

        q = self.request.GET.get("q")
        genre = self.request.GET.get("genre")
        year = self.request.GET.get("year")

        if q:
            qs = qs.filter(Q(name__icontains=q))
        if genre:
            qs = qs.filter(genres__name=genre)
        if year:
            qs = qs.filter(year=year)

        return qs.distinct()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["genres"] = Genre.objects.all().order_by("name")
        ctx["active_genre"] = self.request.GET.get("genre", "")
        ctx["active_year"] = self.request.GET.get("year", "")
        ctx["q"] = self.request.GET.get("q", "")
        return ctx

class ScheduleListView(ListView):
    model = Schedule
    template_name = 'cinema/schedule_list.html'
    context_object_name = 'sessions'
    paginate_by = 10

    def _parse_date(self, name: str):
        value = self.request.GET.get(name)
        if not value:
            return None
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None

    def get_queryset(self):
        qs = (
            Schedule.objects
            .select_related("movie")
            .order_by("movie_start")
        )

        q = self.request.GET.get("q")
        genre = self.request.GET.get("genre")
        date_from = self._parse_date("date_from")
        date_to = self._parse_date("date_to")
        price_min = self.request.GET.get("price_min")
        price_max = self.request.GET.get("price_max")

        if q:
            qs = qs.filter(movie__name__icontains=q)

        if genre:
            qs = qs.filter(movie__genres__name=genre)

        if date_from:
            start = timezone.make_aware(
                datetime.combine(date_from, datetime.min.time()),
                timezone.get_current_timezone()
            )
            qs = qs.filter(movie_start__gte=start)

        if date_to:
            end = timezone.make_aware(
                datetime.combine(date_to, datetime.max.time().replace(microsecond=0)),
                timezone.get_current_timezone()
            )
            qs = qs.filter(movie_start__lte=end)

        if price_min:
            try:
                qs = qs.filter(price__gte=float(price_min))
            except ValueError:
                pass

        if price_max:
            try:
                qs = qs.filter(price__lte=float(price_max))
            except ValueError:
                pass

        return qs.distinct()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["genres"] = Genre.objects.all().order_by("name")

        r = self.request.GET
        ctx.update({
            "q": r.get("q", ""),
            "active_genre": r.get("genre", ""),
            "date_from": r.get("date_from", ""),
            "date_to": r.get("date_to", ""),
            "price_min": r.get("price_min", ""),
            "price_max": r.get("price_max", ""),
        })
        return ctx

