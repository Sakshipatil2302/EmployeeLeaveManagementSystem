from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Leave
from employee.models import Employee
from datetime import datetime

# ==========================
# Show All Leave Requests + Search + Filter
# ==========================
@login_required
def leave_list(request):

    if request.user.is_staff:

        leaves = Leave.objects.all().order_by("-id")

    else:

        employee = get_object_or_404(
            Employee,
            user=request.user
        )

        leaves = Leave.objects.filter(
            employee=employee
        ).order_by("-id")


    # ======================
    # Search Employee Name / ID
    # ======================

    search = request.GET.get("search")

    if search:

        leaves = leaves.filter(

            Q(employee__name__icontains=search)
            |
            Q(employee__employee_id__icontains=search)

        )


    # ======================
    # Status Filter
    # ======================

    status = request.GET.get("status")

    if status:

        leaves = leaves.filter(
            status=status
        )


    # ======================
    # Leave Type Filter
    # ======================

    leave_type = request.GET.get("leave_type")

    if leave_type:

        leaves = leaves.filter(
            leave_type=leave_type
        )


    context = {

        "leaves": leaves,

    }


    return render(
        request,
        "leave_list.html",
        context
    )



# ==========================
# Apply Leave
# ==========================

# ==========================
# Apply Leave
# ==========================

@login_required
def apply_leave(request):

    employee = get_object_or_404(
        Employee,
        user=request.user
    )


    if request.method == "POST":

        leave_type = request.POST.get("leave_type")
        from_date = request.POST.get("from_date")
        to_date = request.POST.get("to_date")
        reason = request.POST.get("reason")


        # Required field validation
        if not leave_type or not from_date or not to_date or not reason:

            return render(
                request,
                "apply_leave.html",
                {
                    "error": "All fields are required"
                }
            )


        # Date validation
        if from_date > to_date:

            return render(
                request,
                "apply_leave.html",
                {
                    "error": "From date cannot be greater than To date"
                }
            )


        # Create Leave
        Leave.objects.create(

            employee=employee,

            leave_type=leave_type,

            from_date=from_date,

            to_date=to_date,

            reason=reason,

            status="Pending"

        )


        return redirect(
            "leave_list"
        )


    return render(
        request,
        "apply_leave.html"
    )

# ==========================
# Update Leave
# ==========================

@login_required
def leave_update(request, pk):

    leave = get_object_or_404(
        Leave,
        id=pk
    )


    if request.method == "POST":


        leave.leave_type = request.POST.get(
            "leave_type"
        )

        leave.from_date = request.POST.get(
            "from_date"
        )

        leave.to_date = request.POST.get(
            "to_date"
        )

        leave.reason = request.POST.get(
            "reason"
        )


        leave.save()


        return redirect(
            "leave_list"
        )


    return render(
        request,
        "leave_update.html",
        {
            "leave": leave
        }
    )



# ==========================
# Delete Leave
# ==========================

@login_required
def leave_delete(request, pk):

    leave = get_object_or_404(
        Leave,
        id=pk
    )


    if request.method == "POST":

        leave.delete()

        return redirect(
            "leave_list"
        )


    return render(
        request,
        "leave_delete.html",
        {
            "leave": leave
        }
    )



# ==========================
# Approve Leave
# ==========================

@login_required
def approve_leave(request, pk):

    if request.user.is_staff:

        leave = get_object_or_404(
            Leave,
            id=pk
        )


        leave.status = "Approved"

        leave.save()


    return redirect(
        "leave_list"
    )



# ==========================
# Reject Leave
# ==========================

@login_required
def reject_leave(request, pk):

    if request.user.is_staff:

        leave = get_object_or_404(
            Leave,
            id=pk
        )


        leave.status = "Rejected"

        leave.save()


    return redirect(
        "leave_list"
    )