from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Post


def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})


# View for a single post; "pk" is the post's primary key (its ID number) from the URL
def post_detail(request, pk):
    # Fetch the Post with that pk, or show a 404 "not found" page if it doesn't exist
    post = get_object_or_404(Post, pk=pk)
    # Send the post to the template as the variable "post"
    return render(request, 'blog/post_detail.html', {'post': post})