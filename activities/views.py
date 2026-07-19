import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .activity_calculator import CarbonCalculator, InvalidActivityInputException

from .forms import ActivityForm
from .models import Activity


@login_required
def add_activity(request):
    if request.method == "POST":
        form = ActivityForm(request.POST)
        if form.is_valid():
            # Store activities in a list before saving (requirement #7).
            activity_instances = [form.save(commit=False, user=request.user)]
            for inst in activity_instances:
                inst.save()  # CO2 computed in model save
            messages.success(request, "Activity added successfully.")
            return redirect("activity_log")
    else:
        form = ActivityForm()

    return render(request, "activities/add_activity.html", {"form": form})


@login_required
def activity_log(request):
    activities = (
        Activity.objects.filter(user=request.user)
        .order_by("-date", "-created_at")
    )

    # Monthly calculations grouped using datetime (requirement #10)
    month_keys = sorted({a.month_key for a in activities})

    monthly_totals = [
        {
            "month": mk,
            "total_kg": sum([float(a.co2_kg) for a in activities if a.month_key == mk]),
        }
        for mk in month_keys
    ]

    # list comprehension used to prepare table data with per-activity CO2 (req #8, #13)
    activity_rows = [
        {
            "id": a.id,
            "activity_type": a.activity_type,
            "distance_or_units": float(a.distance_or_units),
            "date": a.date,
            "co2_kg": float(a.co2_kg),
            "month": a.month_key,
        }
        for a in activities
    ]

    # Also compute total for current month (if any)
    today = datetime.date.today()
    current_month_key = f"{today.year:04d}-{today.month:02d}"
    current_month_total = sum([row["co2_kg"] for row in activity_rows if row["month"] == current_month_key])

    return render(
        request,
        "activities/activity_log.html",
        {
            "activities": activity_rows,
            "monthly_totals": monthly_totals,
            "current_month_total": current_month_total,
            "current_month_key": current_month_key,
        },
    )


@login_required
def edit_activity(request, pk: int):
    activity = get_object_or_404(Activity, pk=pk, user=request.user)

    if request.method == "POST":
        form = ActivityForm(request.POST, instance=activity)
        if form.is_valid():
            # Save recalculates CO2 automatically (req #12)
            form.save(commit=True, user=request.user)
            messages.success(request, "Activity updated.")
            return redirect("activity_log")
    else:
        # present existing value
        initial = {"distance_or_units": str(activity.distance_or_units)}
        form = ActivityForm(instance=activity, initial=initial)

    return render(request, "activities/add_activity.html", {"form": form, "editing": True})


@login_required
def delete_activity(request, pk: int):
    activity = get_object_or_404(Activity, pk=pk, user=request.user)
    if request.method == "POST":
        activity.delete()
        messages.success(request, "Activity deleted.")
        return redirect("activity_log")

    return render(request, "activities/confirm_delete.html", {"activity": activity})


