from django.contrib import admin
from .models import UserProfile, Article, JobPosting

admin.site.register(UserProfile)
admin.site.register(Article)
admin.site.register(JobPosting)


