from django.shortcuts import render, get_object_or_404
from .models import Car, Sale

def car_list(request):
    query = request.GET.get('q', '')
    
    if query:
        cars = Car.objects.filter(model__icontains=query)
    else:
        cars = Car.objects.all()
    
    context = {
        'cars': cars,
        'query': query,
    }
    return render(request, 'cars/list.html', context)

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    
    sales = Sale.objects.filter(car=car)
    
    context = {
        'car': car,
        'sales': sales,
    }
    return render(request, 'cars/detail.html', context)

def car_sales(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    
    sales = Sale.objects.filter(car=car).order_by('-created_at')
    
    total_sales = sales.count()
    total_revenue = sum(sale.car.price for sale in sales) if sales else 0
    
    context = {
        'car': car,
        'sales': sales,
        'total_sales': total_sales,
        'total_revenue': total_revenue,
    }
    return render(request, 'cars/sales.html', context)
