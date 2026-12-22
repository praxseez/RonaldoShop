(function () {
    'use strict';

    var cartList = document.getElementById('cart-list');
    var subtotalEl = document.getElementById('summary-subtotal');
    var discountEl = document.getElementById('summary-discount');
    var totalEl = document.getElementById('summary-total');

    function formatPrice(value) {
        return '$' + value;
    }

    function updateSummary() {
        var items = document.querySelectorAll('.cart-item');
        var subtotal = 0;

        items.forEach(function (item) {
            var price = parseFloat(item.getAttribute('data-price')) || 0;
            var qtyEl = item.querySelector('.quantity-value');
            var qty = parseInt(qtyEl.textContent, 10) || 1;
            subtotal += price * qty;
        });

        if (subtotalEl) subtotalEl.textContent = formatPrice(subtotal);
        if (discountEl) discountEl.textContent = '$0';
        if (totalEl) totalEl.textContent = formatPrice(subtotal);
    }

    if (cartList) {
        cartList.addEventListener('click', function (event) {
            var btn = event.target.closest('.quantity-btn');
            if (btn) {
                var item = btn.closest('.cart-item');
                var qtyEl = item.querySelector('.quantity-value');
                var current = parseInt(qtyEl.textContent, 10) || 1;
                var action = btn.getAttribute('data-action');

                if (action === 'minus' && current > 1) {
                    current -= 1;
                } else if (action === 'plus' && current < 99) {
                    current += 1;
                }

                qtyEl.textContent = current;
                updateSummary();
                return;
            }

            var removeBtn = event.target.closest('.cart-item-remove');
            if (removeBtn) {
                var itemToRemove = removeBtn.closest('.cart-item');
                if (itemToRemove) {
                    itemToRemove.remove();
                    updateSummary();
                }
            }
        });
    }

    updateSummary();
})();