from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Sum
from .models import Medicine, Employee, Sale
from .forms import MedicineForm, EmployeeForm, SaleForm, UserLoginForm
from datetime import date


def is_admin(user):
    """Check if user is admin"""
    return user.is_superuser


def user_login(request):
    """Login view for both admin and employees"""
    if request.user.is_authenticated:
        if request.user.is_superuser:
            return redirect('admin_dashboard')
        else:
            return redirect('employee_dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                if user.is_superuser:
                    return redirect('admin_dashboard')
                else:
                    return redirect('employee_dashboard')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = UserLoginForm()
    
    return render(request, 'pharmacy_app/login.html', {'form': form})


def user_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('login')


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard"""
    total_medicines = Medicine.objects.count()
    total_employees = Employee.objects.count()
    total_sales = Sale.objects.count()
    total_revenue = Sale.objects.aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    # Get low stock medicines (quantity < 10)
    low_stock = Medicine.objects.filter(quantity__lt=10)
    
    # Get expired medicines
    expired_medicines = Medicine.objects.filter(expiry_date__lt=date.today())
    
    context = {
        'total_medicines': total_medicines,
        'total_employees': total_employees,
        'total_sales': total_sales,
        'total_revenue': total_revenue,
        'low_stock': low_stock,
        'expired_medicines': expired_medicines,
    }
    return render(request, 'pharmacy_app/admin_dashboard.html', context)


@login_required
def employee_dashboard(request):
    """Employee dashboard"""
    total_medicines = Medicine.objects.count()
    total_sales = Sale.objects.filter(sold_by=request.user).count()
    my_sales_revenue = Sale.objects.filter(sold_by=request.user).aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    # Get recent sales by this employee
    recent_sales = Sale.objects.filter(sold_by=request.user)[:5]
    
    context = {
        'total_medicines': total_medicines,
        'total_sales': total_sales,
        'my_sales_revenue': my_sales_revenue,
        'recent_sales': recent_sales,
    }
    return render(request, 'pharmacy_app/employee_dashboard.html', context)


# INVENTORY VIEWS
@login_required
def inventory_list(request):
    """View all medicines in inventory"""
    search_query = request.GET.get('search', '')
    
    if search_query:
        medicines = Medicine.objects.filter(
            Q(name__icontains=search_query) | 
            Q(company_name__icontains=search_query) |
            Q(uses__icontains=search_query)
        )
    else:
        medicines = Medicine.objects.all()
    
    context = {
        'medicines': medicines,
        'search_query': search_query,
    }
    return render(request, 'pharmacy_app/inventory_list.html', context)


@login_required
def medicine_add(request):
    """Add new medicine to inventory"""
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine added successfully!')
            return redirect('inventory_list')
    else:
        form = MedicineForm()
    
    return render(request, 'pharmacy_app/medicine_form.html', {'form': form, 'action': 'Add'})


@login_required
def medicine_update(request, pk):
    """Update medicine details"""
    medicine = get_object_or_404(Medicine, pk=pk)
    
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine updated successfully!')
            return redirect('inventory_list')
    else:
        form = MedicineForm(instance=medicine)
    
    return render(request, 'pharmacy_app/medicine_form.html', {'form': form, 'action': 'Update'})


@login_required
def medicine_delete(request, pk):
    """Delete medicine from inventory"""
    medicine = get_object_or_404(Medicine, pk=pk)
    
    if request.method == 'POST':
        medicine.delete()
        messages.success(request, 'Medicine deleted successfully!')
        return redirect('inventory_list')
    
    return render(request, 'pharmacy_app/medicine_confirm_delete.html', {'medicine': medicine})


# SALES VIEWS
@login_required
def sales_list(request):
    """View all sales"""
    if request.user.is_superuser:
        sales = Sale.objects.all()
    else:
        sales = Sale.objects.filter(sold_by=request.user)
    
    total_revenue = sales.aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    context = {
        'sales': sales,
        'total_revenue': total_revenue,
    }
    return render(request, 'pharmacy_app/sales_list.html', context)


@login_required
def sale_add(request):
    """Add new sale"""
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save(commit=False)
            medicine = sale.medicine
            
            # Check if enough stock is available
            if medicine.quantity >= sale.quantity:
                # Reduce medicine quantity
                medicine.quantity -= sale.quantity
                medicine.save()
                
                # Save sale
                sale.sold_by = request.user
                sale.total_price = sale.quantity * medicine.price
                sale.save()
                
                messages.success(request, 'Sale recorded successfully!')
                return redirect('sales_list')
            else:
                messages.error(request, f'Not enough stock! Only {medicine.quantity} units available.')
    else:
        form = SaleForm()
    
    return render(request, 'pharmacy_app/sale_form.html', {'form': form})


# EMPLOYEE VIEWS
@login_required
@user_passes_test(is_admin)
def employee_list(request):
    """View all employees"""
    employees = Employee.objects.all()
    return render(request, 'pharmacy_app/employee_list.html', {'employees': employees})


@login_required
@user_passes_test(is_admin)
def employee_add(request):
    """Add new employee"""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            # Create user
            name = form.cleaned_data['name']
            cnic = form.cleaned_data['cnic']
            contact = form.cleaned_data['contact']
            
            # Generate username
            username = Employee.generate_username(name)
            
            # Check if username exists, if so, regenerate
            while User.objects.filter(username=username).exists():
                username = Employee.generate_username(name)
            
            # Split name into first and last name
            name_parts = name.split()
            first_name = name_parts[0] if name_parts else name
            last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else ''
            
            # Create user with default password
            user = User.objects.create_user(
                username=username,
                password='password',
                first_name=first_name,
                last_name=last_name
            )
            
            # Create employee
            Employee.objects.create(
                user=user,
                cnic=cnic,
                contact=contact
            )
            
            messages.success(request, f'Employee added successfully! Username: {username}, Password: password')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    
    return render(request, 'pharmacy_app/employee_form.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def employee_delete(request, pk):
    """Delete employee"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        user = employee.user
        employee.delete()
        user.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')
    
    return render(request, 'pharmacy_app/employee_confirm_delete.html', {'employee': employee})
