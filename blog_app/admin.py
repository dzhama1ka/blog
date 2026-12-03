from django.contrib import admin
from .models import Album, GuestbookEntry


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'artist',
        'genre',
        'year',
        'rating',
        'is_favorite',
    )

    list_filter = (
        'genre',
        'year',
        'is_favorite',
    )

    search_fields = (
        'title',
        'artist',
    )

    prepopulated_fields = {
        'slug': ('artist', 'title'),
    }

    list_editable = (
        'rating',
        'is_favorite',
    )

    ordering = ('-rating',)

    @admin.register(GuestbookEntry)
    class GuestbookEntryAdmin(admin.ModelAdmin):
        list_display = (
            'full_name',
            'email',
            'checked',
        )

        list_filter = ('checked',)

        list_editable = ('checked',)

        search_fields = (
            'full_name',
            'email',
            'text',
        )

        ordering = ('-id',)