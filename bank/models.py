from django.db import models


class BloodBank(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)

    def __str__(self):
        return self.name


class BloodStock(models.Model):
    BLOOD_GROUPS = [
        ("A+", "A+"),
        ("A-", "A-"),
        ("B+", "B+"),
        ("B-", "B-"),
        ("AB+", "AB+"),
        ("AB-", "AB-"),
        ("O+", "O+"),
        ("O-", "O-"),
    ]

    blood_bank = models.ForeignKey(BloodBank, on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units_available = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.blood_bank.name} - {self.blood_group}"


class Donor(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=3, choices=BloodStock.BLOOD_GROUPS)
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    last_donation = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.name


class BloodRequest(models.Model):
    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=3, choices=BloodStock.BLOOD_GROUPS)
    hospital = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name