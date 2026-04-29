from django.db import models
from django.conf import settings
from apps.movies.models import Movie

class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    user = models.CharField(max_length=100)  # Simplificado; podrías usar un modelo User real más tarde
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])  # 1-5 estrellas
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user} - {self.movie.title} ({self.rating}★)"