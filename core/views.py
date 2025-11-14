from django.shortcuts import render
from .models import Movie
from .serializers import MovieSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter

class MovieViewSet(ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    filter_backends = [SearchFilter]
    search_fields = ['nomi', 'yil']

    def get_queryset(self):
        movies = super().get_queryset()

        muallif = self.request.query_params.get("author")
        if muallif:
            movies = movies.filter(author = muallif)
        return movies