from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from catalog.models import Product
from .models import Order, OrderItem


def cart(request):
    cart_data = request.session.get('cart', {})
    items = []
    total = Decimal('0')

    for key, qty in cart_data.items():
        key_str = str(key)
        if '_' in key_str:
            product_id, size = key_str.split('_', 1)
        else:
            product_id, size = key_str, ''

        try:
            product = Product.objects.select_related('category').get(pk=int(product_id))
        except (Product.DoesNotExist, ValueError):
            continue

        subtotal = product.price * qty
        total += subtotal
        items.append({
            'key': key,
            'product': product,
            'size': size,
            'quantity': qty,
            'subtotal': subtotal,
        })

    return render(request, 'cart/cart.html', {
        'items': items,
        'total': total,
    })


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart_data = request.session.get('cart', {})

    size = (request.POST.get('size') or request.GET.get('size') or '').strip()
    try:
        quantity = int(request.POST.get('quantity') or request.GET.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 1
    if quantity < 1:
        quantity = 1

    # Ключ: id товара + размер, чтобы разные размеры были отдельными карточками
    key = f"{product_id}_{size}" if size else str(product_id)
    cart_data[key] = cart_data.get(key, 0) + quantity
    request.session['cart'] = cart_data
    request.session.modified = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': sum(cart_data.values()),
            'product_id': product_id,
        })

    return redirect(request.META.get('HTTP_REFERER', 'catalog'))


def cart_update(request, key):
    cart_data = request.session.get('cart', {})
    if key in cart_data:
        action = request.POST.get('action')
        if action == 'plus':
            cart_data[key] += 1
        elif action == 'minus':
            cart_data[key] -= 1
            if cart_data[key] <= 0:
                del cart_data[key]
    request.session['cart'] = cart_data
    request.session.modified = True
    return redirect('cart')


def cart_remove(request, key):
    cart_data = request.session.get('cart', {})
    if key in cart_data:
        del cart_data[key]
    request.session['cart'] = cart_data
    request.session.modified = True
    return redirect('cart')


def checkout(request):
    cart_data = request.session.get('cart', {})
    if not cart_data:
        return redirect('cart')

    items = []
    total = Decimal('0')

    for key, qty in cart_data.items():
        if '_' in str(key):
            product_id, size = str(key).split('_', 1)
        else:
            product_id, size = str(key), ''
        try:
            product = Product.objects.get(pk=int(product_id))
        except (Product.DoesNotExist, ValueError):
            continue
        subtotal = product.price * qty
        total += subtotal
        items.append({
            'product': product,
            'size': size,
            'quantity': qty,
            'subtotal': subtotal,
        })

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        comment = request.POST.get('comment', '').strip()

        if not first_name or not email or not phone or not address:
            messages.error(request, 'Заполните обязательные поля')
        else:
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                address=address,
                comment=comment,
                total=total,
            )
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    size=item['size'],
                    quantity=item['quantity'],
                    price=item['product'].price,
                )

            request.session['cart'] = {}
            request.session.modified = True
            return redirect('order_success', order_id=order.id)

    return render(request, 'cart/checkout.html', {
        'items': items,
        'total': total,
    })


def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'cart/order_success.html', {'order': order})