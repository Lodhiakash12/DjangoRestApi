from rest_framework_nested import routers
from django.urls import path, include
from .views import PostViewSet, CommentViewSet

# Main router for posts
router = routers.DefaultRouter()
router.register('posts', PostViewSet, basename='post')

# Nested router for comments under posts
posts_router = routers.NestedDefaultRouter(router, 'posts', lookup='post')
posts_router.register('comments', CommentViewSet, basename='post-comments')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(posts_router.urls)),
]