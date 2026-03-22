from django.shortcuts import render,redirect
from django.http import HttpResponse
# from .forms import CustomRegistrationForm
from django.contrib.auth import UserCreationForm
from django.contrib import messages

# Create your views here.

def register(request):
    if request.method == "POST":
        register_form = UserCreationForm(request.POST)
        if register_form.is_valid():
            register_form.save()
            messages.success(request,"users created successfully!")
            return redirect("todolist")
    else:
        
        register_form = UserCreationForm()
        return render(request,'register.html',{'register_form':register_form})