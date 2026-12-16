from django.contrib import admin
from .models import LandRequest, UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("username", "role", "email", "created_at")
    search_fields = ("username", "email")

@admin.register(LandRequest)
class LandRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "original_filename", "seller_status", "created_at")
    list_filter = ("seller_status", "created_at")
    search_fields = ("buyer__username", "original_filename", "file_sha256")
