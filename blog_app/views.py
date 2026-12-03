from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Album
from django.shortcuts import redirect
from django.contrib import messages
from .models import GuestbookEntry
from .forms import GuestbookForm

def home(request):
    albums = Album.objects.order_by('-id')[:3]

    return render(request, 'home.html', {
        'albums': albums,
    })


def about(request):
    return render(request, 'about.html')


def collection(request):
    albums = Album.objects.order_by('-rating', 'id')

    return render(request, 'collection.html', {
        'albums': albums,
        'stats': {
            'total': albums.count(),
        },
        'best_album': albums.first(),
    })

def post(request, slug=None):
    if slug is None:
        album = Album.objects.first()

        if album is None:
            raise Http404('Альбомы не найдены')
    else:
        album = get_object_or_404(Album, slug=slug)

    return render(request, 'post.html', {
        'album': album,
    })

def guestbook(request):

    if request.method == 'POST':
        form = GuestbookForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.checked = False
            entry.save()

            messages.success(
                request,
                'Спасибо! Ваш отзыв отправлен на модерацию.'
            )

            return redirect('guestbook')

    else:
        form = GuestbookForm()

    entries = GuestbookEntry.objects.filter(
        checked=True
    ).order_by('-id')

    return render(request, 'guestbook.html', {
        'form': form,
        'entries': entries,
    })