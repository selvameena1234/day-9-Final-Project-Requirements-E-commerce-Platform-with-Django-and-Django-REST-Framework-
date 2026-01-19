from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogPostViewSet, CommentViewSet, blog_list_view

router = DefaultRouter()
router.register(r'blog_posts', BlogPostViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('', blog_list_view, name='blog-list'),
    path('api/', include(router.urls)),
]
