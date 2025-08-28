from django.contrib import admin
from .models import Status, Type, Category, Subcategory, Transaction


class SubcategoryInline(admin.TabularInline):
    model = Subcategory
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'type')
    list_filter = ('type',)
    inlines = [SubcategoryInline]

@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('created_date', 'type', 'category', 'subcategory', 'amount', 'status')
    list_filter = ('created_date', 'status', 'type', 'category')
    search_fields = ('comment', 'amount')
