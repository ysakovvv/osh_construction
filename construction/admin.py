from django.contrib import admin
from .models import Service, Order


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']
    list_editable = ['price']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['user', 'service', 'status', 'date', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'phone', 'address']
    list_editable = ['status']
    actions = ['mark_as_completed']

    def mark_as_completed(self, request, queryset):
        queryset.update(status='completed')

    mark_as_completed.short_description = "Тандалган заказдарды аткарылды деп белгилөө"