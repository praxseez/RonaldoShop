from django.contrib import admin
from django.utils.html import format_html

from    .models import Category, Size, Product, ProductSize, ProductImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}  # slug подставляется из name в форме


@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


class ProductSizeInline(admin.TabularInline):
    model = ProductSize
    extra = 1
    min_num = 0
    autocomplete_fields = ('size',)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:80px;max-width:80px;" />',
                obj.image.url,
            )
        return '—'

    preview.short_description = 'Превью'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'category', 'color', 'price',
        'stock_total', 'created_at', 'updated_at',
    )
    list_filter = ('category', 'color', 'created_at')
    search_fields = ('name', 'slug', 'color', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_select_related = ('category',)  # убирает N+1 в списке
    date_hierarchy = 'created_at'
    inlines = [ProductSizeInline, ProductImageInline]
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'category', 'color', 'price'),
        }),
        ('Описание', {
            'fields': ('description',),
        }),
        ('Изображение', {
            'fields': ('main_image',),
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

    def stock_total(self, obj):
        return sum(ps.stock for ps in obj.product_sizes.all())

    stock_total.short_description = 'Всего на складе'


@admin.register(ProductSize)
class ProductSizeAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'size', 'stock')
    list_filter = ('size',)
    search_fields = ('product__name', 'size__name')
    autocomplete_fields = ('product', 'size')
    list_select_related = ('product', 'size')


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'preview')
    search_fields = ('product__name',)
    autocomplete_fields = ('product',)
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:80px;max-width:80px;" />',
                obj.image.url,
            )
        return '—'

    preview.short_description = 'Превью'