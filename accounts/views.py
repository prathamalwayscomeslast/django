from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect


# Dashboard
def dashboard(request):
    return render(request, 'students/dashboard.html')


# Signup
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")

    else:
        form = UserCreationForm()

    return render(request, 'students/signup.html', {'form': form})


# Login
def user_login(request):

    global form
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")

        else:
            form = AuthenticationForm()

    return render(request, 'students/login.html', {'form' : form })


# Logout
def user_logout(request):
    logout(request)
    return redirect('students/login.html')
