from pathlib import Path
ALBUMS = [
    {
        'slug': 'blonde',
        'title': 'Blonde',
        'artist': 'Frank Ocean',
        'genre': 'Alternative R&B',
        'year': 2016,
        'rating': 9.5,
        'tracks': ['Nights', 'Ivy', 'Pink + White'],
        'review': 'Музыка, которая ощущается как воспоминание. '
                  'Интимное звучание, необычная структура '
                  'и невероятная атмосфера.',
    },
    {
        'slug': 'dummy',
        'title': 'Dummy',
        'artist': 'Portishead',
        'genre': 'Trip-hop',
        'year': 1994,
        'rating': 9.2,
        'tracks': ['Roads', 'Glory Box', 'Sour Times'],
        'review': 'Меланхоличный и атмосферный альбом. '
                  'Идеальный саундтрек для ночного города.',
    },
    {
        'slug': 'in-rainbows',
        'title': 'In Rainbows',
        'artist': 'Radiohead',
        'genre': 'Alternative Rock',
        'year': 2007,
        'rating': 9.7,
        'tracks': ['Nude', 'Weird Fishes/Arpeggi', 'Reckoner'],
        'review': 'Удивительное сочетание сложных аранжировок '
                  'и эмоциональной простоты. '
                  'С каждым прослушиванием открывается заново.',
    },
]

for album in ALBUMS:
    album['cover'] = f"images/{album['slug']}.jpg"