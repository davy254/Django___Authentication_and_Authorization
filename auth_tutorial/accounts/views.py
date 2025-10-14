from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegistrationForm


#User registration view
def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()

            #log the user in after registration
            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'registration/register.html', {'form': form})

