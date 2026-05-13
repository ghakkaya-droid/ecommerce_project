from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib import messages
from users.models import CompanyMembership, CompanyRequest
from users.forms import CompanyRequestForm
from .models import Store,Catalog,VendorCatalog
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
            product = form.save(commit=False)
            store_id = request.POST.get("store_id")
            product.store = Store.objects.get(id=store_id)
            product.save()
    
    return redirect ("vendor_dashboard")

# Vendor catalog creation
def create_vendor_catalog(request):
    if request.method == "POST":
        global_catalog_id = request.POST.get("global_catalog")
        
        # 🔷 category selected?
        if not global_catalog_id:
            messages.error(request,"Please select a Global Category.")
        
        # 🔷 get root global category
        try:
            global_catalog = Catalog.objects.get(id=global_catalog_id,parent__isnull=True)
            
        except Catalog.DoesNotExist:
            messages.error(request,"Invalid category selected.")
            return redirect("vendor_dashboard")
        
        # 🔷 duplicate control
        exists = VendorCatalog.objects.filter(user=request.user,
                                              global_catalog = global_catalog,
                                              parent__isnull=True).exists
        if exists:
            messages.warning(request,"This root category already exists.")
            return redirect("vendor_dashboard")
        
        # 🔷 create vendor root category
        VendorCatalog.objects.create(
            user = request.use,
            name=global_catalog.name,
            global_catalog=global_catalog,
            parent=None
        )
        messages.success(request,"Root category created successfully.")
    return redirect("vendor_dashboard")