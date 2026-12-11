from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Employee

# Create your views here.
def home(request):
    #Home page with the total number of employees.
    total = Employee.objects.count()
    return render(request, 'employees/home.html', {'total': total})


def register(request):
    #add a new employee (CREATE).
    if request.method == 'POST':
        # Read the form data
        emp_name = request.POST.get('emp_name', '').strip()
        age = request.POST.get('age', '').strip()
        mobile_no = request.POST.get('mobile_no', '').strip()
        email = request.POST.get('email', '').strip()
        department = request.POST.get('department', '').strip()

        # Mobile number must be unique
        if Employee.objects.filter(mobile_no=mobile_no).exists():
            messages.error(request, 'This mobile number is already registered.')
            return render(request, 'employees/register.html', {'data': request.POST})


        # Email must be unique  
        if Employee.objects.filter(email=email).exists():
            messages.error(request, 'This email is already registered.')
            return render(request, 'employees/register.html', {'data': request.POST})

        
        # Save the employee in the database
        Employee.objects.create(
            emp_name=emp_name,
            age=age,
            mobile_no=mobile_no,
            email=email,
            department=department,
        )
        messages.success(request, 'Employee registered successfully.')
        return redirect('show_all')

    return render(request, 'employees/register.html')


def search(request):
    #Find employees by id and/or name (READ one).
    emp_id = request.GET.get('emp_id', '').strip()
    emp_name = request.GET.get('emp_name', '').strip()
    employees = None  # None means the user has not searched yet

    if emp_id or emp_name:
        employees = Employee.objects.all()
        if emp_id:
            if emp_id.isdigit():
                employees = employees.filter(emp_id=emp_id)
            else:
                employees = employees.none()  # id must be a number
        if emp_name:
            employees = employees.filter(emp_name__icontains=emp_name)  # partial match

    return render(request, 'employees/search.html', {
        'employees': employees,
        'emp_id': emp_id,
        'emp_name': emp_name,
    })


def show_all(request):
    #Show all employees in a table (READ all).
    employees = Employee.objects.all().order_by('emp_id')
    return render(request, 'employees/show_all.html', {'employees': employees})


def update(request, emp_id):
    #Update all fields of one employee (UPDATE).
    #get_object_or_404 uses .get() and shows a 404 page if the id does not exist
    employee = get_object_or_404(Employee, emp_id=emp_id)
    if request.method == 'POST':
        emp_name = request.POST.get('emp_name', '').strip()
        age = request.POST.get('age', '').strip()
        mobile_no = request.POST.get('mobile_no', '').strip()
        email = request.POST.get('email', '').strip()
        department = request.POST.get('department', '').strip()

        # Mobile must be unique
        if Employee.objects.filter(mobile_no=mobile_no).exclude(emp_id=emp_id).exists():
            messages.error(request, 'This mobile number belongs to another employee.')
            return render(request, 'employees/update.html', {'employee': employee})


        # Email must be unique.
        if Employee.objects.filter(email=email).exclude(emp_id=emp_id).exists():
            messages.error(request, 'This email belongs to another employee.')
            return render(request, 'employees/update.html', {'employee': employee})


        # filter().update() changes the row directly in the database
        Employee.objects.filter(emp_id=emp_id).update(
            emp_name=emp_name,
            age=age,
            mobile_no=mobile_no,
            email=email,
            department=department,
        )
        messages.success(request, 'Employee updated successfully.')
        return redirect('show_all')

    return render(request, 'employees/update.html', {'employee': employee})


def delete(request, emp_id):
    #Ask for confirmation, then delete the employee (DELETE).
    employee = get_object_or_404(Employee, emp_id=emp_id)

    if request.method == 'POST':  # user clicked "Yes, delete"
        employee.delete()
        messages.success(request, 'Employee deleted successfully.')
        return redirect('show_all')

    return render(request, 'employees/delete_confirm.html', {'employee': employee})
