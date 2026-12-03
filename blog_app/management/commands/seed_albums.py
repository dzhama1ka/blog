from django.core.management.base import BaseCommand
from blog_app.models import Album
from blog_app.data import ALBUMS


class Command(BaseCommand):
    help = 'Добавление демонстрационных альбомов'

    def handle(self, *args, **options):
        for item in ALBUMS:
            album, created = Album.objects.get_or_create(
                slug=item['slug'],
                defaults={
                    'title': item['title'],
                    'artist': item['artist'],
                    'genre': item['genre'],
                    'year': item['year'],
                    'rating': item['rating'],
                    'review': item['review'],
                    'tracks': '\n'.join(item['tracks']),
                    'cover': item['cover'],
                },
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Добавлен: {album}')
                )
            else:
                self.stdout.write(f'Уже существует: {album}')