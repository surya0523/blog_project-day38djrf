from django.urls import path, include, re_path
from rest_framework.routers import DefaultRouter
from .views import BlogPostViewSet, CommentViewSet, home

# Routers for API
router = DefaultRouter()
router.register(r'blog_posts', BlogPostViewSet, basename='blogpost')

# Nested router for comments within a blog post
router.register(
    r'blog_posts/(?P<post_pk>[^/.]+)/comments', 
    CommentViewSet, 
    basename='blogpost-comments'
)

# API URL patterns with versioning
api_urlpatterns = [
    path('', include(router.urls)),
]

urlpatterns = [
    # Basic home page for the front-end part
    path('', home, name='home'),
    
    # Versioned API Endpoints
    re_path(r'^api/(?P<version>v[1])/blog_posts/$', BlogPostViewSet.as_view({'get': 'list', 'post': 'create'}), name='blogpost-list-v1'),
    re_path(r'^api/(?P<version>v[1])/blog_posts/(?P<pk>\d+)/$', BlogPostViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='blogpost-detail-v1'),
    
    # Generic API Endpoints without explicit versioning
    path('api/', include(api_urlpatterns)),
]