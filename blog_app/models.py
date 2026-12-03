from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Album(models.Model):
    title = models.CharField('Название альбома', max_length=200)
    artist = models.CharField('Исполнитель', max_length=200)
    slug = models.SlugField('URL', max_length=220, unique=True)
    genre = models.CharField('Жанр', max_length=100)
    year = models.PositiveSmallIntegerField('Год выпуска')

    rating = models.DecimalField(
        'Оценка',
        max_digits=3,
        decimal_places=1,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10),
        ],
    )

    review = models.TextField('Рецензия')
    tracks = models.TextField('Любимые треки', blank=True)

    cover = models.CharField(
        'Путь к обложке',
        max_length=255,
        default='images/record.svg',
    )

    listened_at = models.DateField(
        'Дата прослушивания',
        null=True,
        blank=True,
    )

    is_favorite = models.BooleanField(
        'В избранном',
        default=False,
    )

    @property
    def track_list(self):
        return self.tracks.splitlines()

    def __str__(self):
        return f'{self.artist} — {self.title}'

    class Meta:
        verbose_name = 'Альбом'
        verbose_name_plural = 'Альбомы'


class GuestbookEntry(models.Model):
    full_name = models.CharField(
        'ФИО',
        max_length=200,
    )

    email = models.EmailField('Email')

    text = models.TextField('Текст отзыва')

    checked = models.BooleanField(
        'Проверено',
        default=False,
    )

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'