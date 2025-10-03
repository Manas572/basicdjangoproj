from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login,logout

def fun(request):
    if request.user.is_authenticated:
        username=request.user.username
    else:
        username="guest"
    return render(request, 'website/first.html', {"username":username})



def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()   
            login(request, user) 
            return redirect('tweet_list') 
    else:
        form = UserCreationForm()
    return render(request, 'registeration/register.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  
            return redirect('tweet_list')
    else:
        form = AuthenticationForm()
    return render(request, 'registeration/login.html', {'form': form})



def logout_view(request):
    logout(request)  
    return redirect('login')