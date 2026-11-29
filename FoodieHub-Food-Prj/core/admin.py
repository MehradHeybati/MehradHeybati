from django.contrib import admin
from .models import Restaurant, Order, Delivery, Payment, Review, Coupon

admin.site.register(Restaurant)
admin.site.register(Order)
admin.site.register(Delivery)
admin.site.register(Payment)
admin.site.register(Review)
admin.site.register(Coupon)
