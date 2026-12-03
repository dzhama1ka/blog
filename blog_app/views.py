from django.shortcuts import render
from django.http import Http404
from .data import ALBUMS


def home(request):
    return render(request, 'home.html', {
        'albums': ALBUMS[:3],
    })


def about(request):
    return render(request, 'about.html')


def collection(request):
    return render(request, 'collection.html', {
        'albums': ALBUMS,
        'album_count': len(ALBUMS),
    })


def post(request, slug=None):
    if slug is None:
        album = ALBUMS[0]
    else:
        album = next(
            (item for item in ALBUMS if item['slug'] == slug),
            None
        )

    if album is None:
        raise Http404('Альбом не найден')

    return render(request, 'post.html', {
        'album': album,
    })