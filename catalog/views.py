from decimal import Decimal
from django.shortcuts import render, get_object_or_404
from django.db.models import Min, Max, Q
from .models import Product, Category, Size
from cart.models import Order


def index(request):
    return render(request, 'catalog/index.html', {'title': 'Главная'})


def catalog(request):
    base_qs = Product.objects.all()

    price_range = base_qs.aggregate(min_price=Min('price'), max_price=Max('price'))
    min_price = price_range['min_price'] or Decimal('0')
    max_price = price_range['max_price'] or Decimal('0')

    price_min = request.GET.get('price_min', min_price)
    price_max = request.GET.get('price_max', max_price)
    size = request.GET.get('size', '')
    color = request.GET.get('color', '')
    category_slug = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()

    try:
        price_min = Decimal(str(price_min))
    except (ValueError, TypeError):
        price_min = min_price
    try:
        price_max = Decimal(str(price_max))
    except (ValueError, TypeError):
        price_max = max_price

    products = base_qs.select_related('category').prefetch_related(
        'product_sizes__size', 'images'
    )

    if price_min is not None:
        products = products.filter(price__gte=price_min)
    if price_max is not None:
        products = products.filter(price__lte=price_max)

    if size:
        products = products.filter(
            product_sizes__size__name__iexact=size,
            product_sizes__stock__gt=0,
        )

    if color:
        products = products.filter(color__iexact=color)

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(color__icontains=query)
            | Q(category__name__icontains=query)
        )

    products = products.distinct()
    categories = Category.objects.all()
    sizes = Size.objects.all()

    return render(request, 'catalog/catalog.html', {
        'products': products,
        'categories': categories,
        'sizes': sizes,
        'selected_category': category_slug,
        'selected_size': size,
        'selected_color': color,
        'price_min': price_min,
        'price_max': price_max,
        'min_price': min_price,
        'max_price': max_price,
        'query': query,
    })


def orders(request):
    if request.user.is_authenticated:
        user_orders = Order.objects.filter(user=request.user).prefetch_related('items')
    else:
        user_orders = Order.objects.none()
    return render(request, 'catalog/orders.html', {'orders': user_orders})


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category').prefetch_related(
            'product_sizes__size', 'images'
        ),
        slug=slug,
    )

    similar_products = (
        Product.objects.filter(category=product.category)
        .exclude(pk=product.pk)
        .select_related('category')
        .prefetch_related('product_sizes__size')[:4]
    )

    return render(request, 'catalog/product.html', {
        'product': product,
        'similar_products': similar_products,
    })