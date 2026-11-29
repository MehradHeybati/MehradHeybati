from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Order, Review, Delivery, Payment


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("restaurant", "food_name", "quantity", "total_price")
        widgets = {"quantity": forms.NumberInput(attrs={"min": 1})}


class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ("order", "delivery_address")


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ("order", "amount", "payment_method")


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("restaurant", "rating", "comment")
        widgets = {"rating": forms.NumberInput(attrs={"min": 1, "max": 5})}
