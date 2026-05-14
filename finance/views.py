from django.shortcuts import render,redirect,HttpResponse
from django.views import View
from finance.forms import RegisterForm, TransactionForm, GoalForm
from django.contrib.auth import login #built in login use to login
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Transaction, Goal
from django.db.models import Sum
from .admin import TransactionResource
from django.contrib import messages
class RegisterView(View):
    #it shows us a form
    def get(self, request , *args, **kwargs):#we can show form by get
        form = RegisterForm()#blankform
        return render (request , 'finance/register.html',  {'form'  : form})#it will render the file register.html and {'form'  : form} is just like context 'form'(object) which we mention in register.html
    
    #when we fill info in form it will get post reuqest for that we have to wrute post method and post request comes with data  
    #register data and save form and login hokar homae page pr rediret ho jayegaa
        
    def post(self, request , *args, **kwargs):#form with data then save that data and login
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request , user)
            messages.success(request, ' acount creetd succfullyy')
            return redirect('dashboard')  # or 'home' if you have one
        return render(request, 'finance/register.html', {'form': form})
        



class DashboardView(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):

        # Fetch all transactions of user
        transactions = Transaction.objects.filter(user=request.user).order_by('-date')

        # Total Income
        total_income = Transaction.objects.filter(
            user=request.user,
            transaction_type='Income'
        ).aggregate(total=Sum('amount'))['total'] or 0

        # Total Expense
        total_expense = Transaction.objects.filter(
            user=request.user,
            transaction_type='Expense'
        ).aggregate(total=Sum('amount'))['total'] or 0

        # Net Savings
        net_savings = total_income - total_expense
        remaining_savings = net_savings
        goal_progress = []
        goals = Goal.objects.all()
        for goal in goals:
            if remaining_savings >= goal.target_amount:
                goal_progress.append({
                    'goal': goal,
                    'progress': 100
                    })
                remaining_savings -= goal.target_amount   # FIXED
            elif remaining_savings > 0:
                progress = (remaining_savings / goal.target_amount) * 100
                goal_progress.append({
                    'goal': goal,
                    'progress': progress
                    })
                remaining_savings = 0
            else:
                goal_progress.append({
                    'goal': goal,
                    'progress': 0
                    })


        context = {
            'transactions': transactions,
            'total_income': total_income,
            'total_expense': total_expense,
            'net_savings': net_savings,
            'goal_progress' : goal_progress
        }

        return render(request, 'finance/dashboard.html', context)

class TransactionCreateView(LoginRequiredMixin,View):
    def get(self, request , *args, **kwargs):
         form = TransactionForm()
         return render(request , 'finance/transaction_form.html',{'form': form})
    
    def post(self, request , *args, **kwargs):#form with data then save that data and login
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('dashboard')  # or 'home' if you have one
        return render(request, 'finance/register.html', {'form': form})
    
class TransactionListView(LoginRequiredMixin,View):
    def get(self, request , *args, **kwargs):
        transactions = Transaction.objects.filter(user = request.user)
        return render(request , 'finance/transaction_list.html',{'transactions ': transactions })
    

class GoalCreateView(LoginRequiredMixin,View):
    def get(self, request , *args, **kwargs):
         form = GoalForm()
         return render(request , 'finance/goalform.html',{'form': form})
    
    def post(self, request , *args, **kwargs):#form with data then save that data and login
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()
            return redirect('dashboard')  # or 'home' if you have one
        return render(request, 'finance/goalform.html', {'form': form})
    
def export_transactions(request):
    # Get current user's transactions
    user_transactions = Transaction.objects.filter(user=request.user)

    # Create resource
    transactions_resource = TransactionResource()

    # Export dataset
    dataset = transactions_resource.export(queryset=user_transactions)

    # Convert to Excel format
    excel_data = dataset.export('xlsx')

    # Create response
    response = HttpResponse(
        excel_data,
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    # Set file download header
    response['Content-Disposition'] = 'attachment; filename="transactions_report.xlsx"'

    return response
    

    
        
    
    

    







