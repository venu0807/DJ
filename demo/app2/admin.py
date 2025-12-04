from django.contrib import admin
from .models import Book, Product, Order, Employee, Object


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'rating')
    list_filter = ('name','price')
    search_fields = ('name',)
    ordering = ('price',)

class OrderAdmin(admin.ModelAdmin):
    def productname(self,obj):
        return obj.name.name
    
    list_display = ('name', 'productname')




admin.site.register(Book)
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(Employee)
admin.site.register(Object)
