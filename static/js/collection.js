
const searchInput = document.getElementById('album-search');
const table = document.getElementById('album-table');
const tbody = table.querySelector('tbody');
const rows = Array.from(tbody.querySelectorAll('.album-row'));
const headers = table.querySelectorAll('.sort-header');
const resultsCount = document.getElementById('results-count');
const emptyResults = document.getElementById('empty-results');

let currentColumn = 4;
let ascending = false;


// Динамический поиск

function filterAlbums() {
    const query = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;

    rows.forEach(row => {
        const title = row.cells[0].dataset.sort;
        const artist = row.cells[1].dataset.sort;

        const text = `${title} ${artist}`.toLowerCase();
        const matches = text.includes(query);

        row.hidden = !matches;

        if (matches) {
            visibleCount++;
        }
    });

    resultsCount.textContent = visibleCount;
    emptyResults.hidden = visibleCount !== 0;
}

searchInput.addEventListener('input', filterAlbums);


// Сортировка таблицы

headers.forEach(header => {
    header.addEventListener('click', () => {

        const column = Number(header.dataset.column);

        if (currentColumn === column) {
            ascending = !ascending;
        } else {
            ascending = column < 3;
        }

        currentColumn = column;

        rows.sort((a, b) => {
            const valueA = a.cells[column].dataset.sort;
            const valueB = b.cells[column].dataset.sort;

            let result;

            if (column === 3 || column === 4) {
                result = Number(valueA) - Number(valueB);
            } else {
                result = valueA.localeCompare(valueB, undefined, {
                    sensitivity: 'base'
                });
            }

            return ascending ? result : -result;
        });

        rows.forEach(row => {
            tbody.appendChild(row);
        });

        tbody.appendChild(emptyResults);

        // Обновление стрелок сортировки

        headers.forEach(item => {
            item.classList.remove('active');
            item.querySelector('span').textContent = '↕';
            item.parentElement.removeAttribute('aria-sort');
        });

        header.classList.add('active');

        header.querySelector('span').textContent =
            ascending ? '↑' : '↓';

        header.parentElement.setAttribute(
            'aria-sort',
            ascending ? 'ascending' : 'descending'
        );

        filterAlbums();
    });
});

filterAlbums();
