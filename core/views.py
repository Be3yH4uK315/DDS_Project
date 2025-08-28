from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Transaction, Type, Status, Category, Subcategory
from .forms import TransactionForm


def transaction_list(request):
    """Отображение списка всех записей с фильтрацией."""
    transactions = Transaction.objects.select_related('status', 'type', 'category', 'subcategory').all()

    types = Type.objects.all()
    statuses = Status.objects.all()
    categories = Category.objects.all()

    if 'start_date' in request.GET and request.GET['start_date']:
        transactions = transactions.filter(created_date__gte=request.GET['start_date'])
    if 'end_date' in request.GET and request.GET['end_date']:
        transactions = transactions.filter(created_date__lte=request.GET['end_date'])
    if 'type' in request.GET and request.GET['type']:
        transactions = transactions.filter(type_id=request.GET['type'])
    if 'status' in request.GET and request.GET['status']:
        transactions = transactions.filter(status_id=request.GET['status'])
    if 'category' in request.GET and request.GET['category']:
        transactions = transactions.filter(category_id=request.GET['category'])

    context = {
        'transactions': transactions,
        'types': types,
        'statuses': statuses,
        'categories': categories
    }
    return render(request, 'core/transaction_list.html', context)


def transaction_create(request):
    """Создание новой записи."""
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('transaction_list')
    else:
        form = TransactionForm()
    return render(request, 'core/transaction_form.html', {'form': form, 'title': 'Создать запись'})


def transaction_update(request, pk):
    """Редактирование существующей записи."""
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('transaction_list')
    else:
        form = TransactionForm(instance=transaction)
    return render(request, 'core/transaction_form.html', {'form': form, 'title': 'Редактировать запись'})


def transaction_delete(request, pk):
    """Удаление записи."""
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')
    return render(request, 'core/transaction_confirm_delete.html', {'transaction': transaction})


# --- Views для AJAX ---

def load_categories(request):
    """Загружает категории в зависимости от выбранного типа."""
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(type_id=type_id).order_by('name')
    return JsonResponse(list(categories.values('id', 'name')), safe=False)


def load_subcategories(request):
    """Загружает подкатегории в зависимости от выбранной категории."""
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(category_id=category_id).order_by('name')
    return JsonResponse(list(subcategories.values('id', 'name')), safe=False)
