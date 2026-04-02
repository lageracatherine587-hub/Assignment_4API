from django.urls import path
from .views import ArticleListAPIView, ArticleDetailAPIView, DemoDashboardView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobPostingViewSet, ArticleListAPIView

urlpatterns = [
    path('', DemoDashboardView.as_view(), name='demo-dashboard'),
    path('articles/', ArticleListAPIView.as_view(), name='article-list'),
    path('articles/<int:pk>/', ArticleDetailAPIView.as_view(), name='article-detail'),
]

router = DefaultRouter()
router.register(r'jobs', JobPostingViewSet, basename='job')

urlpatterns = [
    path('', include(router.urls)), # This makes /api/jobs/
    path('articles/', ArticleListAPIView.as_view()),
]