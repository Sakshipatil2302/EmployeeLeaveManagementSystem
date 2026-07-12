from django.urls import path
from . import views

urlpatterns = [

    # Login
    path(
        "",
        views.user_login,
        name="login"
    ),

    # Register
    path(
        "register/",
        views.user_register,
        name="register"
    ),

    # Logout
    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),

    # Admin Dashboard
    path(
        "admin-dashboard/",
        views.admin_dashboard,
        name="admin_dashboard"
    ),

    # Employee Dashboard
    path(
        "employee-dashboard/",
        views.employee_dashboard,
        name="employee_dashboard"
    ),

]