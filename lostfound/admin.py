from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = (
        'item_name',
        'category',
        'location',
        'status',
        'contact_name',
        'date_reported'
    )

    list_filter = ('status', 'category')

    search_fields = ('item_name', 'location')


# Register your models here.
