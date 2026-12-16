from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("index.html", views.index, name="index_html"),
    path("register/", views.Register, name="Register"),
    path("register/submit/", views.RegisterAction, name="RegisterAction"),
    path("buyer/login/", views.BuyerLogin, name="BuyerLogin"),
    path("buyer/login/submit/", views.BuyerLoginAction, name="BuyerLoginAction"),
    path("seller/login/", views.SellerLogin, name="SellerLogin"),
    path("seller/login/submit/", views.SellerLoginAction, name="SellerLoginAction"),
    path("buyer/dashboard/", views.BuyerDashboard, name="BuyerDashboard"),
    path("seller/dashboard/", views.SellerDashboard, name="SellerDashboard"),
    path("buyer/request/", views.RequestLand, name="RequestLand"),
    path("buyer/request/submit/", views.RequestLandAction, name="RequestLandAction"),
    path("buyer/status/", views.ViewRequestStatus, name="ViewRequestStatus"),
    path("seller/requests/", views.AcceptReject, name="AcceptReject"),
    path("seller/decision/", views.AcceptRejectAction, name="AcceptRejectAction"),
    path("logout/", views.logout_view, name="logout"),
]
