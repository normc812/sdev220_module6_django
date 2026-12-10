from django.shortcuts import render, get_object_or_404, redirect   # tools to show pages, fetch one record, and send the browser elsewhere
from django.utils import timezone                                  # for the current date and time
from .models import Post                                           # the Post model

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})


# View for a single post; "pk" is the post's primary key (its ID number) from the URL
# add a new view function called post_detail that takes the request and pk as parameters. Use get_object_or_404 to fetch the Post with that pk, or show a 404 "not found" page if it doesn't exist. Then, send the post to the template as the variable "post".
def post_detail(request, pk):
    # Fetch the Post with that pk, or show a 404 "not found" page if it doesn't exist
    post = get_object_or_404(Post, pk=pk)
    # Send the post to the template as the variable "post"
    return render(request, 'blog/post_detail.html', {'post': post})