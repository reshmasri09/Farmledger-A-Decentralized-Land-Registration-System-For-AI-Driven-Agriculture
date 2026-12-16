from django.db import models


class UserProfile(models.Model):
    ROLE_CHOICES = [("Buyer", "Buyer"), ("Seller", "Seller")]
    username = models.CharField(max_length=80, unique=True)
    password_hash = models.CharField(max_length=256)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} ({self.role})"


class LandRequest(models.Model):
    STATUS_CHOICES = [("Pending", "Pending"), ("Accepted", "Accepted"), ("Rejected", "Rejected")]
    buyer = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="land_requests")
    original_filename = models.CharField(max_length=255)
    stored_file = models.FileField(upload_to="land_requests/")
    file_sha256 = models.CharField(max_length=64)
    ai_status = models.CharField(max_length=80, default="Not evaluated (model artifacts unavailable)")
    seller_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request #{self.pk} by {self.buyer.username}"
