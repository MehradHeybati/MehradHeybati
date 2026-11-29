from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("restaurants/", views.restaurants, name="restaurants"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="core/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("orders/", views.orders, name="orders"),
    path("orders/new/", views.add_order, name="add_order"),
    path("delivery/", views.delivery, name="delivery"),
    path("payments/", views.payments, name="payments"),
    path("reviews/", views.reviews, name="reviews"),
    path("coupons/", views.coupons, name="coupons"),
]
