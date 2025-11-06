from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'price', 'is_available', 'created_at']
    list_filter = ['is_available', 'created_at', 'author']
    search_fields = ['title', 'author', 'description']
    list_editable = ['price', 'is_available']
    prepopulated_fields = {}