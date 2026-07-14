import json

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Sum

from .models import (
    BloodBank,
    BloodStock,
    BloodRequest,
    Donor,
)

from .forms import (
    BloodRequestForm,
    DonorForm,
)


# =====================================
# Home Page
# =====================================
def home(request):
    blood_group = request.GET.get("blood_group")
    city = request.GET.get("city")

    stocks = BloodStock.objects.select_related("blood_bank")

    if blood_group:
        stocks = stocks.filter(blood_group=blood_group)

    if city:
        stocks = stocks.filter(
            blood_bank__city__icontains=city
        )

    context = {
        "stocks": stocks,
        "selected_group": blood_group,
        "selected_city": city,
        "blood_groups": BloodStock.BLOOD_GROUPS,
    }

    return render(request, "home.html", context)


# =====================================
# User Registration
# =====================================
def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")

    else:
        form = UserCreationForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )


# =====================================
# Blood Bank List
# =====================================
def bloodbanks(request):

    bloodbanks = BloodBank.objects.all().order_by("name")

    return render(
        request,
        "bloodbanks.html",
        {
            "bloodbanks": bloodbanks
        }
    )


# =====================================
# Blood Bank Details
# =====================================
def bloodbank_detail(request, pk):

    bloodbank = get_object_or_404(
        BloodBank,
        pk=pk
    )

    stocks = BloodStock.objects.filter(
        blood_bank=bloodbank
    ).order_by("blood_group")

    return render(
        request,
        "bloodbank_detail.html",
        {
            "bloodbank": bloodbank,
            "stocks": stocks,
        }
    )


# =====================================
# Blood Request
# =====================================
def request_blood(request):

    if request.method == "POST":

        form = BloodRequestForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")

    else:
        form = BloodRequestForm()

    return render(
        request,
        "request_blood.html",
        {
            "form": form
        }
    )


# =====================================
# Donor Registration
# =====================================
def donate(request):

    if request.method == "POST":

        form = DonorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("donors")

    else:
        form = DonorForm()

    return render(
        request,
        "donate.html",
        {
            "form": form
        }
    )


# =====================================
# Donor Search
# =====================================
def donors(request):

    blood_group = request.GET.get("blood_group")
    city = request.GET.get("city")

    donor_list = Donor.objects.all()

    if blood_group:
        donor_list = donor_list.filter(
            blood_group=blood_group
        )

    if city:
        donor_list = donor_list.filter(
            city__icontains=city
        )

    context = {
        "donors": donor_list,
        "selected_group": blood_group,
        "selected_city": city,
        "blood_groups": BloodStock.BLOOD_GROUPS,
    }

    return render(
        request,
        "donors.html",
        context
    )


# =====================================
# Dashboard
# =====================================
def dashboard(request):

    total_bloodbanks = BloodBank.objects.count()
    total_donors = Donor.objects.count()
    total_requests = BloodRequest.objects.count()
    total_stock_records = BloodStock.objects.count()

    total_units = (
        BloodStock.objects.aggregate(
            Sum("units_available")
        )["units_available__sum"] or 0
    )

    recent_requests = BloodRequest.objects.order_by(
        "-created_at"
    )[:5]

    chart_labels = []
    chart_data = []

    for group, label in BloodStock.BLOOD_GROUPS:

        units = (
            BloodStock.objects.filter(
                blood_group=group
            ).aggregate(
                Sum("units_available")
            )["units_available__sum"] or 0
        )

        chart_labels.append(group)
        chart_data.append(units)

    context = {
        "total_bloodbanks": total_bloodbanks,
        "total_donors": total_donors,
        "total_requests": total_requests,
        "total_stock_records": total_stock_records,
        "total_units": total_units,
        "recent_requests": recent_requests,

        "chart_labels": json.dumps(chart_labels),
        "chart_data": json.dumps(chart_data),
    }

    return render(
        request,
        "dashboard.html",
        context
    )