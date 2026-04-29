from django.db import migrations


def create_sample_movies(apps, schema_editor):
    Genre = apps.get_model('movies', 'Genre')
    Movie = apps.get_model('movies', 'Movie')

    comedy, _ = Genre.objects.get_or_create(
        name='Comedia',
        defaults={'description': 'Películas con tono humorístico y entretenimiento ligero.'}
    )

    movie, created = Movie.objects.get_or_create(
        title='Hoppers',
        defaults={
            'synopsis': 'Hoppers es una película estadounidense de comedia y ciencia ficción animada de 2026 producida por Pixar Animation Studios para Walt Disney Pictures.',
            'release_date': '2026-02-28',
            'duration_minutes': 100,
            'is_active': True,
        }
    )

    if created:
        movie.genres.add(comedy)


def remove_sample_movies(apps, schema_editor):
    Genre = apps.get_model('movies', 'Genre')
    Movie = apps.get_model('movies', 'Movie')

    Movie.objects.filter(title='Hoppers').delete()
    Genre.objects.filter(name='Comedia').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('movies', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_movies, reverse_code=remove_sample_movies),
    ]
