from django.contrib import admin
from .models import BloodBank, BloodStock, Donor, BloodRequest


@admin.register(BloodBank)
class BloodBankAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'city',
        'phone',
        'email',
    )

    search_fields = (
        'name',
        'city',
    )


@admin.register(BloodStock)
class BloodStockAdmin(admin.ModelAdmin):
    list_display = (
        'blood_bank',
        'blood_group',
        'units_available',
    )

    list_filter = (
        'blood_group',
    )


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'blood_group',
        'city',
        'phone',
        'last_donation',
    )

    list_filter = (
        'blood_group',
        'city',
    )

    search_fields = (
        'name',
        'city',
    )


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = (
        'patient_name',
        'blood_group',
        'hospital',
        'city',
        'contact',
        'created_at',
    )

    list_filter = (
        'blood_group',
        'city',
    )

    search_fields = (
        'patient_name',
        'hospital',
        'city',
    )