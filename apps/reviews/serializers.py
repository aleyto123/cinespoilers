from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(source='movie.title', read_only=True)  # Para mostrar el título de la película

    class Meta:
        model = Review
        fields = ['id', 'movie', 'movie_title', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']