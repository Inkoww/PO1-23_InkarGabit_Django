from django.contrib import admin

from .models import Product, ProductCategory, Basket

admin.site.register(ProductCategory)

    
class BasketAdmin(admin.TabularInline):
    model = Basket
    fields=('product', 'quantity', 'created_timestamp')
    readonly_fields=('created_timestamp',)
    extra = 0

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price','quantity')
    search_fields = ('name', 'description', 'price', 'quantity', 'image', 'category')
    readonly_fields = ('description',)
