from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'movie', 'rating', 'created_at')
    list_filter = ('rating', 'created_at', 'movie')
    search_fields = ('user', 'comment', 'movie__title')
    readonly_fields = ('created_at',)
