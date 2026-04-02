from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    has_active_subscription = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - Subscribed: {self.has_active_subscription}"

class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    is_premium = models.BooleanField(default=False)
    source = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class JobPosting(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=100)
    company_name = models.CharField(max_length=255)
    salary_range = models.CharField(max_length=100)
    application_link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at'] # Requirement: Order by newest first

    def __str__(self):
        return self.title