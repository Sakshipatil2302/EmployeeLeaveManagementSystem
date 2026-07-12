from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from employee.models import Employee
from leaveapp.models import Leave


# ----------------------------
# Login
# ----------------------------
def user_login(request):

    if request.user.is_authenticated:

        if request.user.is_staff:
            return redirect("admin_dashboard")

        return redirect("employee_dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_staff:
                return redirect("admin_dashboard")

            return redirect("employee_dashboard")

        return render(
            request,
            "login.html",
            {
                "error": "Invalid Username or Password"
            }
        )

    return render(request, "login.html")


# ----------------------------
# Register
# ----------------------------
def user_register(request):

    if request.method == "POST":

        name = request.POST.get("name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        department = request.POST.get("department")
        mobile = request.POST.get("mobile")
        date_of_joining = request.POST.get("date_of_joining")

        if password != confirm_password:

            return render(
                request,
                "register.html",
                {
                    "error": "Passwords do not match."
                }
            )

        if User.objects.filter(username=username).exists():

            return render(
                request,
                "register.html",
                {
                    "error": "Username already exists."
                }
            )

        if User.objects.filter(email=email).exists():

            return render(
                request,
                "register.html",
                {
                    "error": "Email already exists."
                }
            )

        user = User.objects.create_user(

            username=username,
            email=email,
            password=password

        )

        Employee.objects.create(

            user=user,

            employee_id=f"EMP{user.id:03}",

            name=name,

            email=email,

            department=department,

            mobile=mobile,

            date_of_joining=date_of_joining

        )

        messages.success(
            request,
            "Registration Successful. Please Login."
        )

        return redirect("login")

    return render(request, "register.html")


# ----------------------------
# Logout
# ----------------------------
@login_required
def user_logout(request):

    logout(request)

    return redirect("login")


# ----------------------------
# Admin Dashboard
# ----------------------------
@login_required
def admin_dashboard(request):

    if not request.user.is_staff:
        return redirect("employee_dashboard")

    context = {
        "total_employee": Employee.objects.count(),
        "total_leave": Leave.objects.count(),
        "pending": Leave.objects.filter(status="Pending").count(),
        "approved": Leave.objects.filter(status="Approved").count(),
        "rejected": Leave.objects.filter(status="Rejected").count(),
    }

    return render(
        request,
        "admin_dashboard.html",
        context
    )
# ----------------------------
# Employee Dashboard
# ----------------------------
@login_required
def employee_dashboard(request):

    if request.user.is_staff:

        return redirect("admin_dashboard")

    employee = Employee.objects.get(
        user=request.user
    )

    context = {

        "employee": employee,

        "total_leave": Leave.objects.filter(
            employee=employee
        ).count(),

        "pending": Leave.objects.filter(
            employee=employee,
            status="Pending"
        ).count(),

        "approved": Leave.objects.filter(
            employee=employee,
            status="Approved"
        ).count(),

        "rejected": Leave.objects.filter(
            employee=employee,
            status="Rejected"
        ).count(),

    }

    return render(
        request,
        "employee_dashboard.html",
        context
    )