# Generated initial migration for the FarmLedger local demo.
import django.db.models.deletion
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="UserProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("username", models.CharField(max_length=80, unique=True)),
                ("password_hash", models.CharField(max_length=256)),
                ("phone", models.CharField(max_length=20)),
                ("email", models.EmailField(max_length=254)),
                ("role", models.CharField(choices=[("Buyer", "Buyer"), ("Seller", "Seller")], max_length=10)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="LandRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("original_filename", models.CharField(max_length=255)),
                ("stored_file", models.FileField(upload_to="land_requests/")),
                ("file_sha256", models.CharField(max_length=64)),
                ("ai_status", models.CharField(default="Not evaluated (model artifacts unavailable)", max_length=80)),
                ("seller_status", models.CharField(choices=[("Pending", "Pending"), ("Accepted", "Accepted"), ("Rejected", "Rejected")], default="Pending", max_length=10)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("buyer", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="land_requests", to="LandApp.userprofile")),
            ],
        ),
    ]
