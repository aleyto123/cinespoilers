from django.db import migrations


def create_sample_review(apps, schema_editor):
    Movie = apps.get_model('movies', 'Movie')
    Review = apps.get_model('reviews', 'Review')

    movie = Movie.objects.filter(title='Hoppers').first()
    if not movie:
        return

    Review.objects.get_or_create(
        movie=movie,
        user='UsuarioEjemplo',
        defaults={
            'rating': 5,
            'comment': 'Muy buena película, divertida y con gran ritmo.',
        }
    )


def remove_sample_review(apps, schema_editor):
    Review = apps.get_model('reviews', 'Review')
    Review.objects.filter(user='UsuarioEjemplo', comment='Muy buena película, divertida y con gran ritmo.').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('reviews', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_review, reverse_code=remove_sample_review),
    ]
