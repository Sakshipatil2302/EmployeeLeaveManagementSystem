from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee


import re

# Show all employees
def employee_list(request):

    employees = Employee.objects.all()

    return render(
        request,
        "employee_list.html",
        {
            "employees": employees
        }
    )



# Add employee
def employee_add(request):

    if request.method == "POST":

        employee_id = request.POST.get("employee_id")
        name = request.POST.get("name")
        email = request.POST.get("email")
        department = request.POST.get("department")
        mobile = request.POST.get("mobile")


        if not re.match(r'^[0-9]{10}$', mobile):

            return render(
                request,
                "employee_add.html",
                {
                    "error":"Mobile number must contain exactly 10 digits"
                }
            )
        date_of_joining = request.POST.get("date_of_joining")


        Employee.objects.create(

            employee_id=employee_id,
            name=name,
            email=email,
            department=department,
            mobile=mobile,
            date_of_joining=date_of_joining

        )


        return redirect("employee_list")


    return render(
        request,
        "employee_add.html"
    )



# Update employee
def employee_update(request, pk):

    employee = get_object_or_404(
        Employee,
        id=pk
    )


    if request.method == "POST":

        employee.employee_id = request.POST.get("employee_id")
        employee.name = request.POST.get("name")
        employee.email = request.POST.get("email")
        employee.department = request.POST.get("department")
        employee.mobile = request.POST.get("mobile")
        employee.date_of_joining = request.POST.get("date_of_joining")


        employee.save()


        return redirect("employee_list")


    return render(
        request,
        "employee_update.html",
        {
            "employee": employee
        }
    )



# Delete employee
def employee_delete(request, pk):

    employee = get_object_or_404(
        Employee,
        id=pk
    )


    if request.method == "POST":

        employee.delete()

        return redirect("employee_list")


    return render(
        request,
        "employee_delete.html",
        {
            "employee": employee
        }
    )