from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import HttpRequest
from .forms import CompanyRequestForm
from .models import CompanyMembership
from .models import CompanyRequest
from products.models import Store,Product,Catalog
from products.forms import StoreForm,ProductForm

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

    # 🔹 login değilse home göster
    if not user.is_authenticated:
        return render(request, "core/base.html")

    # 🔹 profile yoksa home göster
    try:
        profile = user.userprofile
    except:
        return render(request, "core/base.html")

    # 🔹 role bazlı yönlendirme
    if profile.user_type == 'vendor':
        return redirect('vendor_dashboard')
    elif profile.user_type == 'client':
        return redirect('client_dashboard')
    elif profile.user_type == 'staff':
        return redirect('admin:index')

    # 🔹 fallback
    return render(request, "core/base.html")

def vendor_dashboard(request: HttpRequest):
    user: User = request.user

    if not user.is_authenticated:
        return redirect("login")

    company_form = CompanyRequestForm()
    store_form = StoreForm(user=user)
    product_form = ProductForm()
    global_catalogs = Catalog.objects.filter(parent__isnull=True)

    membership = CompanyMembership.objects.filter(user=user).first()
    memberships = CompanyMembership.objects.filter(user=user)
    stores = Store.objects.filter(company__memberships__user=user)
    products = Product.objects.filter(
        store__company__memberships__user=user
        )
    catalogs = Catalog.objects.filter(parent__isnull=False)

    pending_requests = CompanyRequest.objects.filter(
        user=user,
        status='pending'
    ).count()

    has_pending = pending_requests > 0

    # 🟢 COMPANY VAR
    if membership:
        return render(request, "users/vendor_dashboard.html", {
            "page_title": "Vendor Dashboard",
            "has_company": True,
            "company": membership.company,
            "pending_requests": pending_requests,
            "pending": has_pending,
            "company_form": company_form,
            "store_form": store_form,
            "product_form": product_form,
            "catalogs": catalogs,
            "memberships": memberships,
            "stores": stores,
            "products": products,
            "open_store_modal": False,
            "global_catalogs": global_catalogs,
        })

    # 🟡 SADECE PENDING VAR
    if has_pending:
        return render(request, "users/vendor_dashboard.html", {
            "page_title": "Vendor Dashboard",
            "has_company": False,
            "pending": True,
            "pending_requests": pending_requests,
            "company_form": company_form,
            "store_form": store_form,
            "product_form": product_form,
            "catalogs": catalogs,
            "memberships": memberships,
            "stores": stores,
            "products": products,
            "open_store_modal": False,
            "global_catalogs": global_catalogs,
        })

    # ⚪ HİÇBİR ŞEY YOK
    return render(request, "users/vendor_dashboard.html", {
        "page_title": "Vendor Dashboard",
        "has_company": False,
        "pending": False,
        "company_form": company_form,
        "store_form": store_form,
        "product_form": product_form,
        "catalogs": catalogs,
        "memberships": memberships,
        "stores": stores,
        "products": products,
        "open_store_modal": False,
        "global_catalogs": global_catalogs,
    })

def client_dashboard(request):
    return render(request, "users/client_dashboard.html",{
        "page_title": f"Client Dashboard"
    })

def company_request_create(request):
    if request.method == 'POST':
        form = CompanyRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('vendor_dashboard')
    else:
        form = CompanyRequestForm()
    
    # fallback sayfa
    return render(request, 'users/company_request.html', {
        'form': form,
        'page_title': 'Company Request'
    })