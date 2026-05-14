from django import forms
from django.contrib.auth.forms import UserCreationForm #built in hepls to make form
from django.contrib.auth.models import User # built in user model helps to store a data
from finance.models import Transaction,  Goal

class RegisterForm (UserCreationForm):# registerform inherit usercreationform to create a form
    email = forms.EmailField()#--->this is custom feild which we can create as per our convinence
    class Meta:
        model = User #use User model to save Data
        fields = ['username' , 'email' , 'password1' , 'password2'] # this field already present in User

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['title', 'amount' , 'transaction_type' , 'date' , 'category']
class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['title', 'target_amount' , 'deadline']
