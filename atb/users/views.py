from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Реєстрація успішна!')
            return redirect('homepage')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})