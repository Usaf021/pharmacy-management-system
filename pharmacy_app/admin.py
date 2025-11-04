from django.contrib import admin
from .models import Medicine, Employee, Sale


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ['name', 'company_name', 'price', 'quantity', 'mfg_date', 'expiry_date', 'is_expired']
    list_filter = ['company_name', 'expiry_date']
    search_fields = ['name', 'company_name', 'uses']
    ordering = ['name']
    list_per_page = 20


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'user', 'cnic', 'contact', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'cnic']
    ordering = ['user__username']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Full Name'


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['medicine', 'quantity', 'total_price', 'sold_by', 'sale_date']
    list_filter = ['sale_date', 'sold_by']
    search_fields = ['medicine__name', 'sold_by__username']
    ordering = ['-sale_date']
    readonly_fields = ['total_price', 'sale_date']
    list_per_page = 20
