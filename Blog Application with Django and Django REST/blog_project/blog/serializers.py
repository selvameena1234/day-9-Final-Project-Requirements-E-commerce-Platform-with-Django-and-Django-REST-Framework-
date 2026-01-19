from rest_framework import serializers 
from .models import BlogPost, Comment 
class CommentSerializer(serializers.ModelSerializer): 
    class Meta: 
        model = Comment 
        fields = ['id', 'author', 'content', 'created_at'] 
class BlogPostSerializer(serializers.ModelSerializer): 
    comments = CommentSerializer(many=True, read_only=True) 
    class Meta: 
        model = BlogPost 
        fields = ['id', 'title', 'content', 'author', 'created_at', 'updated_at', 'comments']