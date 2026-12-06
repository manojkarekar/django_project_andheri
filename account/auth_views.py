from django.shortcuts import render , redirect
# from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login



from .forms import CustomRegisterForm
from django.contrib import messages


def register_view(request):
    if request.method == 'POST':
        register_form = CustomRegisterForm(request.POST)
        if register_form.is_valid():
            register_form.save()
            messages.success(request,"Your account was created...")
    else:
        register_form = CustomRegisterForm()

    return render(request,"account/register.html",{"form":register_form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(
            request,
            username=username,
            password=password,
        )
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid username or password.")
    return render(request, "account/login.html")