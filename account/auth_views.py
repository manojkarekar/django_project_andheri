from django.shortcuts import render , redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def register_view(request):


    if request.method == 'POST':
        register_form = UserCreationForm(request.POST)

        if register_form.is_valid():
            register_form.save()
            messages.success(request,"Your account was created...")

    else:
        register_form = UserCreationForm()

    return render(request,"account/register.html",{"form":register_form})