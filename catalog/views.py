from django.shortcuts import render

def index(request):
    return render(request, 'catalog/index.html', {'title': 'Главная'})

def catalog(request):
    return render(request, 'catalog/catalog.html')

def orders(request):
    return render(request, 'catalog/orders.html')

def cart(request):
    return render(request, 'catalog/cart.html')

def account(request):
    return render(request, 'catalog/account.html')

def product(request):
    return render(request, 'catalog/product .html')
