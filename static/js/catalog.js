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
        var MAX = Number(minInput.max);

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

            minValue.textContent = '$' + min;
            maxValue.textContent = '$' + max;

            var left = ((min - MIN) / (MAX - MIN)) * 100;
            var right = ((max - MIN) / (MAX - MIN)) * 100;
            fill.style.left = left + '%';
            fill.style.width = (right - left) + '%';
        }

        minInput.addEventListener('input', updatePrice);
        maxInput.addEventListener('input', updatePrice);
        updatePrice();
    }

    document.querySelectorAll('.size-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            btn.classList.toggle('active');
        });
    });

    document.querySelectorAll('.color-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            btn.classList.toggle('active');
        });
    });
})();