from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Order

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.user == order.user or request.user.role in ['manager', 'admin']:
        items = order.items.all()
        return render(request, 'orders/order_detail.html', {'order': order, 'items': items})
    else:
        return HttpResponseForbidden("Это не ваш заказ!")