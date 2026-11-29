from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from .forms import RegisterForm, OrderForm, DeliveryForm, PaymentForm, ReviewForm
from .models import Restaurant, Order, Delivery, Payment, Review, Coupon


def home(request):
    return render(request, "core/home.html", {
        "restaurants": Restaurant.objects.filter(is_active=True)[:6]
    })


def restaurants(request):
    return render(request, "core/restaurants.html", {
        "restaurants": Restaurant.objects.filter(is_active=True)
    })


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "core/form_page.html", {"form": form, "title": "Create account"})


@login_required
def add_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.customer = request.user
            order.save()
            messages.success(request, "Your order has been placed.")
            return redirect("orders")
    else:
        form = OrderForm()
    return render(request, "core/form_page.html", {"form": form, "title": "Place an order"})


@login_required
def orders(request):
    data = Order.objects.filter(customer=request.user).select_related("restaurant")
    return render(request, "core/orders.html", {"orders": data})


@login_required
def delivery(request):
    data = Delivery.objects.filter(order__customer=request.user).select_related("order")
    if request.method == "POST":
        form = DeliveryForm(request.POST)
        if form.is_valid() and form.cleaned_data["order"].customer == request.user:
            form.save()
            messages.success(request, "Delivery details saved.")
            return redirect("delivery")
    else:
        form = DeliveryForm()
    return render(request, "core/delivery.html", {"deliveries": data, "form": form})


@login_required
def payments(request):
    data = Payment.objects.filter(order__customer=request.user).select_related("order")
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid() and form.cleaned_data["order"].customer == request.user:
            payment = form.save(commit=False)
            payment.payment_status = "Recorded (demo)"
            payment.save()
            messages.success(request, "Demo payment record saved. No money was charged.")
            return redirect("payments")
    else:
        form = PaymentForm()
    return render(request, "core/payments.html", {"payments": data, "form": form})


@login_required
def reviews(request):
    data = Review.objects.filter(customer=request.user).select_related("restaurant")
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.customer = request.user
            review.save()
            messages.success(request, "Review submitted.")
            return redirect("reviews")
    else:
        form = ReviewForm()
    return render(request, "core/reviews.html", {"reviews": data, "form": form})


def coupons(request):
    data = Coupon.objects.filter(is_active=True)
    return render(request, "core/coupons.html", {"coupons": data})
