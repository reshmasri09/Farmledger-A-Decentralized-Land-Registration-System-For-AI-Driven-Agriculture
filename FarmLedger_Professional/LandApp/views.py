import hashlib
from functools import wraps
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.files.storage import default_storage
from django.http import HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .models import LandRequest, UserProfile


def current_profile(request):
    profile_id = request.session.get("profile_id")
    if not profile_id:
        return None
    return UserProfile.objects.filter(pk=profile_id).first()


def role_required(role):
    def decorator(view):
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            profile = current_profile(request)
            if not profile or profile.role != role:
                messages.error(request, f"Please sign in as a {role.lower()} to continue.")
                return redirect("BuyerLogin" if role == "Buyer" else "SellerLogin")
            request.profile = profile
            return view(request, *args, **kwargs)
        return wrapped
    return decorator


def index(request):
    return render(request, "index.html")


def Register(request):
    return render(request, "Register.html")


@require_http_methods(["POST"])
def RegisterAction(request):
    username = request.POST.get("t1", "").strip()
    password = request.POST.get("t2", "")
    phone = request.POST.get("t3", "").strip()
    email = request.POST.get("t4", "").strip()
    role = request.POST.get("t5", "")
    if not all([username, password, phone, email]) or role not in ("Buyer", "Seller"):
        messages.error(request, "Please complete every field with a valid user type.")
        return render(request, "Register.html", status=400)
    if len(phone) != 10 or not phone.isdigit():
        messages.error(request, "Contact number must contain exactly 10 digits.")
        return render(request, "Register.html", status=400)
    if UserProfile.objects.filter(username__iexact=username).exists():
        messages.error(request, "That username is already registered.")
        return render(request, "Register.html", status=400)
    UserProfile.objects.create(username=username, password_hash=make_password(password), phone=phone, email=email, role=role)
    messages.success(request, "Signup Process Completed. Please log in.")
    return redirect("Register")


def _login(request, role, template):
    if request.method == "GET":
        return render(request, template)
    username = request.POST.get("username", "").strip()
    password = request.POST.get("password", "")
    profile = UserProfile.objects.filter(username__iexact=username, role=role).first()
    if not profile or not check_password(password, profile.password_hash):
        messages.error(request, "Invalid login details.")
        return render(request, template, status=401)
    request.session.cycle_key()
    request.session["profile_id"] = profile.pk
    messages.success(request, f"Welcome, {profile.username}!")
    return redirect("BuyerDashboard" if role == "Buyer" else "SellerDashboard")


def BuyerLogin(request):
    return _login(request, "Buyer", "BuyerLogin.html")


def SellerLogin(request):
    return _login(request, "Seller", "SellerLogin.html")


def BuyerLoginAction(request):
    return HttpResponseNotAllowed(["GET", "POST"]) if request.method not in ("GET", "POST") else _login(request, "Buyer", "BuyerLogin.html")


def SellerLoginAction(request):
    return HttpResponseNotAllowed(["GET", "POST"]) if request.method not in ("GET", "POST") else _login(request, "Seller", "SellerLogin.html")


@role_required("Buyer")
def BuyerDashboard(request):
    items = LandRequest.objects.filter(buyer=request.profile).order_by("-created_at")
    return render(request, "BuyerScreen.html", {"profile": request.profile, "requests": items})


@role_required("Seller")
def SellerDashboard(request):
    items = LandRequest.objects.select_related("buyer").order_by("-created_at")
    return render(request, "SellerScreen.html", {"profile": request.profile, "requests": items})


@role_required("Buyer")
def RequestLand(request):
    return render(request, "RequestLand.html")


@role_required("Buyer")
@require_http_methods(["POST"])
def RequestLandAction(request):
    uploaded = request.FILES.get("t1")
    if not uploaded:
        messages.error(request, "Choose a transaction file before submitting.")
        return redirect("RequestLand")
    if uploaded.size > 10 * 1024 * 1024:
        messages.error(request, "File is too large. Maximum allowed size is 10 MB.")
        return redirect("RequestLand")
    digest = hashlib.sha256()
    for chunk in uploaded.chunks():
        digest.update(chunk)
    uploaded.seek(0)
    record = LandRequest(buyer=request.profile, original_filename=Path(uploaded.name).name, file_sha256=digest.hexdigest())
    record.stored_file.save(Path(uploaded.name).name, uploaded, save=False)
    record.save()
    messages.success(request, "Land request saved in the local demo database. AI analysis and blockchain/IPFS anchoring are not active in this demo.")
    return redirect("BuyerDashboard")


@role_required("Buyer")
def ViewRequestStatus(request):
    return redirect("BuyerDashboard")


@role_required("Seller")
def AcceptReject(request):
    return redirect("SellerDashboard")


@role_required("Seller")
@require_http_methods(["POST"])
def AcceptRejectAction(request):
    record = get_object_or_404(LandRequest, pk=request.POST.get("request_id"))
    action = request.POST.get("status")
    if action not in ("Accepted", "Rejected"):
        return HttpResponseForbidden("Invalid decision")
    record.seller_status = action
    record.save(update_fields=["seller_status"])
    messages.success(request, f"Request #{record.pk} marked {action.lower()}.")
    return redirect("SellerDashboard")


def logout_view(request):
    request.session.flush()
    return redirect("index")
