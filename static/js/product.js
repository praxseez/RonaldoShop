(function () {
    'use strict';

    var mainImg = document.getElementById('product-main-img');
    var thumbs = document.querySelectorAll('.thumb');

    thumbs.forEach(function (thumb) {
        thumb.addEventListener('click', function () {
            thumbs.forEach(function (t) {
                t.classList.remove('active');
            });
            thumb.classList.add('active');

            var newSrc = thumb.getAttribute('data-image');
            if (newSrc && mainImg) {
                mainImg.src = newSrc;
            }
        });
    });

    var sizeOptions = document.querySelectorAll('.size-option');

    sizeOptions.forEach(function (btn) {
        btn.addEventListener('click', function () {
            sizeOptions.forEach(function (b) {
                b.classList.remove('active');
            });
            btn.classList.add('active');
        });
    });

    var valueEl = document.getElementById('quantity-value');
    var quantityBtns = document.querySelectorAll('.quantity-btn');

    if (valueEl) {
        quantityBtns.forEach(function (btn) {
            btn.addEventListener('click', function () {
                var current = parseInt(valueEl.textContent, 10) || 1;
                var action = btn.getAttribute('data-action');

                if (action === 'minus' && current > 1) {
                    current -= 1;
                } else if (action === 'plus' && current < 99) {
                    current += 1;
                }

                valueEl.textContent = current;
            });
        });
    }
})();