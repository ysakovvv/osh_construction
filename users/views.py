from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def register(request):
    """Катталуу view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Ийгиликтүү катталдыңыз!')
            return redirect('construction:home')
        else:
            messages.error(request, 'Катталууда ката кетти. Форманы туура толтуруңуз.')
    else:
        form = UserCreationForm()

    return render(request, 'users/register.html', {'form': form})