
// ========================================
// ON REPEAT — Interactive Effects
// ========================================

const albumCards = document.querySelectorAll('.album-card');

const reducedMotion = window.matchMedia(
    '(prefers-reduced-motion: reduce)'
);

const maxRotation = 10;


// ===== Наклон карточек =====

albumCards.forEach(card => {

    let bounds = null;

    card.addEventListener('pointerenter', event => {

        if (event.pointerType !== 'mouse') {
            return;
        }

        const rect = card.getBoundingClientRect();

        bounds = {
            left: rect.left + window.scrollX,
            top: rect.top + window.scrollY,
            width: rect.width,
            height: rect.height
        };

    });


    card.addEventListener('pointermove', event => {

        if (
            reducedMotion.matches ||
            event.pointerType !== 'mouse' ||
            !bounds
        ) {
            return;
        }

        const x = event.pageX - bounds.left;
        const y = event.pageY - bounds.top;

        // Положение курсора в диапазоне от 0 до 1

        const percentX = Math.max(
            0, Math.min(1, x / bounds.width)
        );

        const percentY = Math.max(
            0, Math.min(1, y / bounds.height)
        );


        // Расчёт углов наклона

        const rotateY =
            (percentX - 0.5) * maxRotation * 2;

        const rotateX =
            (0.5 - percentY) * maxRotation * 2;


        // Передаём значения в CSS

        card.style.setProperty(
            '--rotate-x',
            `${rotateX}deg`
        );

        card.style.setProperty(
            '--rotate-y',
            `${rotateY}deg`
        );

        card.style.setProperty(
            '--mouse-x',
            `${percentX * 100}%`
        );

        card.style.setProperty(
            '--mouse-y',
            `${percentY * 100}%`
        );

    });


    // Возвращаем карточку в исходное положение

    function resetCard() {

        bounds = null;

        card.style.setProperty('--rotate-x', '0deg');
        card.style.setProperty('--rotate-y', '0deg');
        card.style.setProperty('--mouse-x', '50%');
        card.style.setProperty('--mouse-y', '50%');

    }

    card.addEventListener('pointerleave', resetCard);
    card.addEventListener('pointercancel', resetCard);

});
