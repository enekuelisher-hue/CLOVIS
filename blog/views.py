from django.shortcuts import render
import random

# Your blog content
blogs = [
    "Welcome to my personal blog! I'm excited to share my journey learning Django.",
    "Today I learned about Django's MTV architecture. It's amazing how organized everything is!",
    "Just built my first Django application. The feeling of seeing your code work is incredible!",
    "Django templates are powerful! I can create reusable components easily.",
    "The Django admin interface automatically generates admin panels - so convenient!"
]

# Use your local images - update these filenames to match your actual images
images = [
    "images/image1.jpg",
    "images/image2.jpg", 
    "images/image3.jpg",
    "images/image4.jpg",
    # Add more if you have more images
]

def blog(request):
    """Display random blog post and image"""
    random_blog = random.choice(blogs)
    random_image = random.choice(images)
    
    context = {
        'blog': random_blog,
        'image': random_image,
        'title': 'My Personal Blog'
    }
    return render(request, 'blog/blog.html', context)

def show_all(request):
    """Display all blog posts and images"""
    context = {
        'all_blogs': zip(blogs, images),
        'title': 'All Blog Posts'
    }
    return render(request, 'blog/show_all.html', context)

def about(request):
    """Display about page"""
    context = {
        'title': 'About Me'
    }
    return render(request, 'blog/about.html', context)