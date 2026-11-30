from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .forms import CustomLoginForm
from .forms import CustomUserCreationForm
from django.contrib import messages

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        # دریافت داده‌ها از HTML
        username_input = request.POST.get('username')
        email_input = request.POST.get('email')
        password_input = request.POST.get('password')

        # انتخاب شناسه برای لاگین (اولویت با یوزرنیم)
        login_identifier = None
        if username_input and username_input.strip():
            login_identifier = username_input.strip()
        elif email_input and email_input.strip():
            login_identifier = email_input.strip()

        if login_identifier and password_input:
            # تلاش برای لاگین
            user = authenticate(request, username=login_identifier, password=password_input)
            
            if user is not None:
                login(request, user)
                return redirect('/')
            else:
                messages.error(request, "نام کاربری/ایمیل یا رمز عبور اشتباه است.")
        else:
            messages.error(request, "لطفاً فیلدهای لازم را پر کنید.")

    return render(request, 'accounts/login.html')
@login_required
def logout_view(request):
    logout(request)
    return redirect('/')
   

def signup_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form= CustomUserCreationForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('/')
                
        form= CustomUserCreationForm()
        context= {'form':form}
        return render(request,'accounts/signup.html',context)
    else:
        return redirect('/')

