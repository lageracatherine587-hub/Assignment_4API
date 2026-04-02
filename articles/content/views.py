from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import Article
from .serializers import ArticleSerializer
from django.views.generic import TemplateView
from rest_framework import viewsets
from .models import JobPosting
from .serializers import JobPostingSerializer

# Add this above your API views
class DemoDashboardView(TemplateView):
    template_name = 'content/demo.html'

# Custom Pagination
class ArticlePagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'

class ArticleListAPIView(generics.ListAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    pagination_class = ArticlePagination
    
    # Search Engine Features
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['source', 'is_premium'] # Exact match filter
    search_fields = ['title', 'content']        # Text search
    ordering_fields = ['created_at']            # Sorting

class ArticleDetailAPIView(generics.RetrieveAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    # No permission classes strictly required here because 
    # the serializer handles the read-only paywall logic securely.

# Custom Pagination for Jobs (Requirement: 10 per page)
class JobPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class JobPostingViewSet(viewsets.ModelViewSet):
    # Requirement: Order by created_at (newest first)
    queryset = JobPosting.objects.all().order_by('-created_at')
    serializer_class = JobPostingSerializer
    pagination_class = JobPagination
    
    # Requirement: Search & Filtering Engine
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Requirement: Filter by location
    filterset_fields = ['location']
    
    # Requirement: Search by title and description
    search_fields = ['title', 'description']
    
    # Optional: Allow user to specifically order by created_at in the URL
    ordering_fields = ['created_at']