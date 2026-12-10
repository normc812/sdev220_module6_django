from django.shortcuts import render, get_object_or_404, redirect   # tools to show pages, fetch one record, and send the browser elsewhere
from django.utils import timezone                                  # for the current date and time

from .models import Post, Comment                                  # the Post and Comment models

# Import the form for creating and editing posts
from .forms import PostForm, CommentForm

# A lock that sends logged-out visitors to the login page
from django.contrib.auth.decorators import login_required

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

# View for writing a new post

@login_required
def post_new(request):
    # POST means the form was submitted
    if request.method == "POST":
        # Load the typed data into the form
        form = PostForm(request.POST)
        # Check that every required field is filled in
        if form.is_valid():
            # Build the post but don't save it yet
            post = form.save(commit=False)
            # Stamp the logged-in user as the author
            post.author = request.user
            # Publish it now (Card 3 removes this line)
            # post.published_date = timezone.now()
            # Write it to the database
            post.save()
            # Go to the new post's page
            return redirect('post_detail', pk=post.pk)
    else:
        # First visit: show a blank form
        form = PostForm()
    # Show the form page
    return render(request, 'blog/post_edit.html', {'form': form})


# View for editing an existing post
@login_required
def post_edit(request, pk):
    # Get the post being edited, or show a 404 page
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        # instance=post means update this post instead of making a new one
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # Card 3 removes this line
            # post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        # Show the form pre-filled with the current post
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})

# View listing drafts (posts with no publish date), oldest first
@login_required
def post_draft_list(request):
    posts = Post.objects.filter(published_date__isnull=True).order_by('created_date')
    return render(request, 'blog/post_draft_list.html', {'posts': posts})


# View that publishes one post
@login_required
def post_publish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Only act on a form submit, never on a plain link
    if request.method == 'POST':
        # Use the publish() method from models.py
        post.publish()
    return redirect('post_detail', pk=pk)


# View that deletes one post
@login_required
def post_remove(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Same safety check: only delete on a form submit
    if request.method == 'POST':
        post.delete()
    # Back to the home page
    return redirect('post_list')

# View where a visitor writes a comment on one post
def add_comment_to_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            # Build the comment without saving yet
            comment = form.save(commit=False)
            # Attach it to this post
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        # First visit: show a blank comment form
        form = CommentForm()
    return render(request, 'blog/add_comment_to_post.html', {'form': form})


# Approve a comment (logged-in users only)
@login_required
def comment_approve(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    comment.approve()
    return redirect('post_detail', pk=comment.post.pk)


# Delete a comment (logged-in users only)
@login_required
def comment_remove(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    # Remember the post before the comment is deleted
    post_pk = comment.post.pk
    comment.delete()
    return redirect('post_detail', pk=post_pk)