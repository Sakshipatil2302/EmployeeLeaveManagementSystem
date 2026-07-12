from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path("", include("accounts.urls")),

    path("employee/", include("employee.urls")),

    path("leave/", include("leaveapp.urls")),

    path("admin/", admin.site.urls),

]