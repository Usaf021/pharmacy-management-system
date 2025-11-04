from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Dashboards
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/employee/', views.employee_dashboard, name='employee_dashboard'),
    
    # Inventory URLs
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/add/', views.medicine_add, name='medicine_add'),
    path('inventory/update/<int:pk>/', views.medicine_update, name='medicine_update'),
    path('inventory/delete/<int:pk>/', views.medicine_delete, name='medicine_delete'),
    
    # Sales URLs
    path('sales/', views.sales_list, name='sales_list'),
    path('sales/add/', views.sale_add, name='sale_add'),
    
    # Employee URLs
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/delete/<int:pk>/', views.employee_delete, name='employee_delete'),
]
