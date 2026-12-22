(function () {
    'use strict';

    document.querySelectorAll('.filter-head').forEach(function (head) {
        head.addEventListener('click', function () {
            head.closest('.filter-block').classList.toggle('is-closed');
        });
    });

    var minInput = document.getElementById('price-min');
    var maxInput = document.getElementById('price-max');
    var minValue = document.getElementById('price-min-value');
    var maxValue = document.getElementById('price-max-value');
    var fill = document.getElementById('price-track-fill');

    if (minInput && maxInput) {
        var MIN = Number(minInput.min);
        var MAX = Number(maxInput.max);

        function updatePrice() {
            var min = Number(minInput.value);
            var max = Number(maxInput.value);

            if (min > max) {
                if (document.activeElement === minInput) {
                    min = max;
                    minInput.value = min;
                } else {
                    max = min;
                    maxInput.value = max;
                }
            }

            if (minValue) minValue.textContent = '$' + min;
            if (maxValue) maxValue.textContent = '$' + max;

            var range = MAX - MIN || 1;
            var left = ((min - MIN) / range) * 100;
            var right = ((max - MIN) / range) * 100;
            if (fill) {
                fill.style.left = left + '%';
                fill.style.width = (right - left) + '%';
            }
        }

        minInput.addEventListener('input', updatePrice);
        maxInput.addEventListener('input', updatePrice);
        updatePrice();
    }

    var sizeInput = document.getElementById('size-input');
    document.querySelectorAll('.size-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            var isActive = btn.classList.contains('active');

            document.querySelectorAll('.size-btn').forEach(function (b) {
                b.classList.remove('active');
            });

            if (isActive) {
                if (sizeInput) sizeInput.value = '';
            } else {
                btn.classList.add('active');
                if (sizeInput) sizeInput.value = btn.dataset.size || '';
            }
        });
    });

    var colorInput = document.getElementById('color-input');
    document.querySelectorAll('.color-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            var isActive = btn.classList.contains('active');

            document.querySelectorAll('.color-btn').forEach(function (b) {
                b.classList.remove('active');
            });

            if (isActive) {
                if (colorInput) colorInput.value = '';
            } else {
                btn.classList.add('active');
                if (colorInput) colorInput.value = btn.dataset.color || '';
            }
        });
    });

    document.querySelectorAll('.add-to-cart-btn').forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            var url = btn.getAttribute('href');

            fetch(url, {
                headers: { 'X-Requested-With': 'XMLHttpRequest' }
            })
            .then(function (response) { return response.json(); })
            .then(function (data) {
                if (data.success) {
                    btn.textContent = 'Добавлено';
                    setTimeout(function () {
                        btn.textContent = 'Заказать';
                    }, 1000);
                    var badge = document.querySelector('.cart-badge');
                    if (badge) badge.textContent = data.cart_count;
                }
            })
            .catch(function () {
                window.location.href = url;
            });
        });
    });

    var searchForm = document.getElementById('search-form');
    if (searchForm) {
        var searchInput = searchForm.querySelector('.search-input');
        if (searchInput) {
            searchInput.addEventListener('keydown', function (e) {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    searchForm.submit();
                }
            });
        }
    }
})();