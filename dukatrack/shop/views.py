from django.contrib.auth.decorators import login_required
from .models import Product, StockLog

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_not_required
from django.utils import timezone
from django.db.models import F
from .models import Product, Sale, Expense, Restock
from .forms import ProductForm, SaleForm, ExpenseForm, RestockForm
from .context import get_lang, get_text, localize_form, product_name, MONTHS
from functools import wraps
from django.http import HttpResponseForbidden

def owner_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_superuser:
            return HttpResponseForbidden("Owners only.")
        return view_func(request, *args, **kwargs)
    return wrapper
def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/products.html', {'products': products})

def add_product(request):
    form = localize_form(ProductForm(request.POST or None), get_lang(request))
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'shop/add_product.html', {'form': form})

def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = localize_form(ProductForm(request.POST or None, instance=product), get_lang(request))
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'shop/edit_product.html', {'form': form, 'product': product})

def record_sale(request):
    T = get_text(request)
    form = localize_form(SaleForm(request.POST or None), get_lang(request))
    if form.is_valid():
        sale = form.save(commit=False)
        product = sale.product
        if sale.quantity > product.quantity:
            messages.error(request, T['msg_no_stock'])
        else:
            product.quantity -= sale.quantity
            product.save()
            sale.save()
            messages.success(request, T['msg_sale_ok'])
            return redirect('record_sale')
    return render(request, 'shop/record_sale.html', {'form': form})

def dashboard(request):
    today = timezone.localdate()
    sales = Sale.objects.filter(date__date=today).select_related('product')
    context = {
        'total_sales': sum(s.total() for s in sales),
        'total_profit': sum(s.profit() for s in sales),
        'count': sales.count(),
        'low_stock': Product.objects.filter(quantity__lte=F('low_stock_level')),
        'recent': sales.order_by('-date')[:5],
    }
    return render(request, 'shop/dashboard.html', context)

def sales_history(request):
    sales = Sale.objects.select_related('product').order_by('-date')
    start = request.GET.get('start')
    end = request.GET.get('end')
    if start:
        sales = sales.filter(date__date__gte=start)
    if end:
        sales = sales.filter(date__date__lte=end)
    context = {
        'sales': sales[:100],
        'total': sum(s.total() for s in sales),
        'profit': sum(s.profit() for s in sales),
        'start': start or '',
        'end': end or '',
    }
    return render(request, 'shop/history.html', context)

def add_expense(request):
    form = localize_form(ExpenseForm(request.POST or None), get_lang(request))
    if form.is_valid():
        form.save()
        return redirect('reports')
    return render(request, 'shop/add_expense.html', {'form': form})

def restock(request):
    T = get_text(request)
    form = localize_form(RestockForm(request.POST or None), get_lang(request))
    if form.is_valid():
        r = form.save(commit=False)
        p = r.product
        if r.unit_cost:
            p.buying_price = r.unit_cost
        else:
            r.unit_cost = p.buying_price
        r.save()
        p.quantity += r.quantity
        p.save()
        messages.success(request, T['msg_stock_added'])
        return redirect('restock')
    log = Restock.objects.select_related('product').order_by('-date')[:20]
    return render(request, 'shop/restock.html', {'form': form, 'log': log})

def reports(request):
    lang = get_lang(request)
    try:
        year = int(request.GET.get('year', ''))
    except ValueError:
        year = timezone.localdate().year

    sales = Sale.objects.filter(date__year=year).select_related('product')
    expenses = Expense.objects.filter(date__year=year)

    months = [{'name': MONTHS[lang][m], 'sales': 0, 'profit': 0, 'expenses': 0}
              for m in range(12)]
    products = {}
    for s in sales:
        row = months[timezone.localtime(s.date).month - 1]
        row['sales'] += s.total()
        row['profit'] += s.profit()
        p = products.setdefault(s.product_id, {'name': product_name(s.product, lang),
                                               'units': 0, 'revenue': 0, 'profit': 0})
        p['units'] += s.quantity
        p['revenue'] += s.total()
        p['profit'] += s.profit()
    for e in expenses:
        months[e.date.month - 1]['expenses'] += e.amount
    for row in months:
        row['net'] = row['profit'] - row['expenses']

    product_rows = sorted(products.values(), key=lambda r: r['profit'], reverse=True)
    total_profit = sum(r['profit'] for r in months)
    total_expenses = sum(r['expenses'] for r in months)
    context = {
        'year': year,
        'months': months,
        'product_rows': product_rows,
        'total_sales': sum(r['sales'] for r in months),
        'total_profit': total_profit,
        'total_expenses': total_expenses,
        'net': total_profit - total_expenses,
        'expenses': expenses.order_by('-date')[:10],
        'chart_data': {
            'labels': [r['name'] for r in months],
            'sales': [float(r['sales']) for r in months],
            'profit': [float(r['profit']) for r in months],
            'expenses': [float(r['expenses']) for r in months],
            'p_labels': [r['name'] for r in product_rows],
            'p_profit': [float(r['profit']) for r in product_rows],
        },
    }
    return render(request, 'shop/reports.html', context)

@login_not_required
def set_lang(request, code):
    if code in ('en', 'sw'):
        request.session['lang'] = code
    return redirect(request.META.get('HTTP_REFERER', 'home'))
@owner_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        if product.sale_set.exists():
            if get_lang(request) == 'sw':
                messages.error(request, 'Bidhaa hii ina historia ya mauzo, haiwezi kufutwa.')
            else:
                messages.error(request, 'This product has sales history, so it cannot be deleted.')
        else:
            product.delete()
    return redirect('product_list')
@login_required
def item_log(request):
    logs = StockLog.objects.select_related('product')
    selected = request.GET.get('product', '')
    if selected:
        logs = logs.filter(product_id=selected)
    return render(request, 'shop/item_log.html', {
        'logs': logs[:200],
        'products': Product.objects.all(),
        'selected': selected,
    })