from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from users.models import CompanyMembership, CompanyRequest
from users.forms import CompanyRequestForm
from .models import Store
from .forms import ProductForm,StoreForm
from users.models import Company



# Create your views here.

def home(request):
    return render(request,"core/base.html")

@login_required
def create_store(request):

    if request.method == "POST":
        form = StoreForm(
            request.POST, 
            request.FILES,
            user=request.user,
            company_id=request.POST.get("company_id"))

        if form.is_valid():
            store = form.save(commit=False)
            company_id = request.POST.get("company_id")
            company = Company.objects.filter(
                id=company_id,
                memberships__user=request.user
                ).first()
            if not company:
                return redirect("vendor_dashboard")
            store.company = company
            store.save()
            return redirect("vendor_dashboard")

        # ❌ form invalid → render ama eksiksiz context ile
        user = request.user

        membership = CompanyMembership.objects.filter(user=user).first()
        memberships = CompanyMembership.objects.filter(user=user)
        stores = Store.objects.filter(company__memberships__user=user)

        pending_requests = CompanyRequest.objects.filter(
            user=user,
            status='pending'
        ).count()

        has_pending = pending_requests > 0

        return render(request, "users/vendor_dashboard.html", {
            "store_form": form,
            "company_form": CompanyRequestForm(),
            "open_store_modal": True,
            "memberships": memberships,
            "stores": stores,
            "has_company": bool(membership),
            "company": membership.company if membership else None,
            "pending_requests": pending_requests,
            "pending": has_pending,
        })

    return redirect("vendor_dashboard")

@login_required
def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
    else:
        form = ProductForm()
    return render(request,"products/create_product.html",{"form":form})