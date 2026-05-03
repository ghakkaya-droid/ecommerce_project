from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

# Signup view:
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request,"registration/signup.html",{"form":form})

# redirect function for after signin
def redirect_user(request):
    user = request.user
    try:
        profile = user.userprofile
    except:
        return redirect("/")
    if profile.user_type == 'vendor':
        return redirect("vendor_dashboard/")
    elif profile.user_type == 'client':
        return redirect("productlist/")
    return redirect("/")

def vendor_dashboard(request):
    return render(request, "users/vendor_dashboard.html")

def client_dashboard(request):
    return render(request, "users/client_dashboard.html")