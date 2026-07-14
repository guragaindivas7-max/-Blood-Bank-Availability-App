from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # ==========================
    # Home
    # ==========================
    path('', views.home, name='home'),

    # ==========================
    # Dashboard
    # ==========================
    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    # ==========================
    # Blood Banks
    # ==========================
    path(
        'bloodbanks/',
        views.bloodbanks,
        name='bloodbanks'
    ),

    path(
        'bloodbank/<int:pk>/',
        views.bloodbank_detail,
        name='bloodbank_detail'
    ),

    # ==========================
    # Blood Requests
    # ==========================
    path(
        'request-blood/',
        views.request_blood,
        name='request_blood'
    ),

    # ==========================
    # Donor Registration
    # ==========================
    path(
        'donate/',
        views.donate,
        name='donate'
    ),

    # ==========================
    # Donor Search
    # ==========================
    path(
        'donors/',
        views.donors,
        name='donors'
    ),

    # ==========================
    # User Registration
    # ==========================
    path(
        'register/',
        views.register,
        name='register'
    ),

    # ==========================
    # Login
    # ==========================
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # ==========================
    # Logout
    # ==========================
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
]