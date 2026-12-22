(function () {
    'use strict';

    var mainImg = document.getElementById('product-main-img');
    document.querySelectorAll('.thumb').forEach(function (thumb) {
        thumb.addEventListener('click', function () {
            document.querySelectorAll('.thumb').forEach(function (t) {
                t.classList.remove('active');
            });
            thumb.classList.add('active');
            if (mainImg && thumb.dataset.image) {
                mainImg.src = thumb.dataset.image;
            }
        });
    });

    var sizeInput = document.getElementById('selected-size-input');
    var sizeButtons = document.querySelectorAll('.size-option');

    sizeButtons.forEach(function (btn) {
        btn.addEventListener('click', function () {
            if (btn.disabled) return;
            sizeButtons.forEach(function (b) {
                b.classList.remove('active');
            });
            btn.classList.add('active');
            if (sizeInput) sizeInput.value = btn.dataset.size || '';
        });
    });

    var activeSize = document.querySelector('.size-option.active');
    if (activeSize && sizeInput) {
        sizeInput.value = activeSize.dataset.size || '';
    }

    var quantityValue = document.getElementById('quantity-value');
    var quantityInput = document.getElementById('selected-quantity-input');
    var qty = 1;

    document.querySelectorAll('.quantity-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            var action = btn.dataset.action;
            if (action === 'plus') qty += 1;
            if (action === 'minus' && qty > 1) qty -= 1;
            if (quantityValue) quantityValue.textContent = qty;
            if (quantityInput) quantityInput.value = qty;
        });
    });

    var addForm = document.getElementById('product-add-form');
    if (addForm) {
        addForm.addEventListener('submit', function (e) {
            e.preventDefault();
            var formData = new FormData(addForm);

            fetch(addForm.action, {
                method: 'POST',
                body: formData,
                headers: { 'X-Requested-With': 'XMLHttpRequest' },
            })
            .then(function (r) { return r.json(); })
            .then(function (data) {
                if (data.success) {
                    var badge = document.querySelector('.cart-badge');
                    if (badge) badge.textContent = data.cart_count;
                    var btn = addForm.querySelector('.product-add-to-cart');
                    if (btn) {
                        var oldText = btn.textContent;
                        btn.textContent = 'Добавлено';
                        setTimeout(function () { btn.textContent = oldText; }, 1000);
                    }
                }
            });
        });
    }
})();