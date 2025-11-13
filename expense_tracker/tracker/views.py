from django.shortcuts import render, redirect
from .models import Expense
from django.contrib import messages

def expense_list(request):
    expenses = Expense.objects.all()
    return render(request, 'tracker/expense_list.html', {'expenses': expenses})

def delete_expense(request, expense_id):
    try:
        expense = Expense.objects.get(id=expense_id)
        expense.delete()
        messages.success(request, "Expense deleted successfully.")
    except Expense.DoesNotExist:
        messages.error(request, "Expense not found.")
    return redirect('expense_list')

def add_expense(request):
    if request.method == "POST":
        name = request.POST['name']
        amount = request.POST['amount']
        category = request.POST['category']
        
        # Validation
        if not name or not amount or not category:
            messages.error(request, "All fields are required.")
            return render(request, 'tracker/add_expense.html')
        
        try:
            amount = float(amount)  # Ensure amount is a float
            Expense.objects.create(name=name, amount=amount, category=category)
            return redirect('expense_list')
        except ValueError:
            messages.error(request, "Invalid amount. Please enter a valid number.")
            return render(request, 'tracker/add_expense.html')
    
    return render(request, 'tracker/add_expense.html')
