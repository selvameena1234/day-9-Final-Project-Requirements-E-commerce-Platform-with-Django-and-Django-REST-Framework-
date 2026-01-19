from django.shortcuts import render

from rest_framework import viewsets
from rest_framework.permissions import (
    IsAuthenticatedOrReadOnly,
)

from .models import BlogPost, Comment
from .serializers import BlogPostSerializer, CommentSerializer
from .permissions import IsOwnerOrReadOnly


# ======================================================
# TEMPLATE VIEW (HTML PAGE)
# ======================================================
def blog_list_view(request):
    posts = BlogPost.objects.all()
    return render(request, 'blog/blog_list.html', {'posts': posts})


# ======================================================
# API VIEWSETS (DRF)
# ======================================================
class BlogPostViewSet(viewsets.ModelViewSet):
    """
    BlogPost API:
    - Anyone can READ (GET)
    - Only authenticated users can CREATE
    - Only owners can UPDATE / DELETE
    """
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """
    Comment API:
    - Anyone can READ (GET)
    - Only authenticated users can CREATE
    - Only owners can UPDATE / DELETE
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
