# Import Django's settings so we can reference the project's user model
from django.conf import settings
# Import Django's ORM tools for defining database models
from django.db import models
# Import timezone helpers for time-zone-aware dates and times
from django.utils import timezone


# Post is a database model: Django creates one table for it,
# and each Post object is one row in that table
class Post(models.Model):
    # The user who wrote the post. ForeignKey links each post to one user.
    # AUTH_USER_MODEL points to whatever user model the project uses
    # (by default, Django's built-in User).
    # on_delete=CASCADE: if the user is deleted, their posts are deleted too.
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    # Short text field for the post's title, limited to 200 characters
    title = models.CharField(max_length=200)
    # Long text field for the post body, with no length limit
    text = models.TextField()
    # Date and time the post was created.
    # default=timezone.now fills this in automatically with the current time.
    created_date = models.DateTimeField(default=timezone.now)
    # Date and time the post was published.
    # blank=True lets forms (like the admin) leave it empty,
    # null=True lets the database store it as empty (NULL).
    # An empty value means the post is still a draft.
    published_date = models.DateTimeField(blank=True, null=True)

    # Method that publishes a post by setting its published date to now
    def publish(self):
        # Record the current time as the publication time
        self.published_date = timezone.now()
        # Write the change to the database
        self.save()

    # Controls how a Post is displayed as text,
    # for example in the admin and in the shell
    
        # Return only this post's approved comments
    def approved_comments(self):
        return self.comments.filter(approved_comment=True)
    
    def __str__(self):
        # Show the post's title
        return self.title
    
    # Comment is a second model: each comment belongs to one post
class Comment(models.Model):
    # Link to the post; related_name lets a post use post.comments
    # on_delete=CASCADE: deleting the post deletes its comments
    post = models.ForeignKey('blog.Post', on_delete=models.CASCADE, related_name='comments')
    # Commenter's name
    author = models.CharField(max_length=200)
    # The comment text
    text = models.TextField()
    # Filled in automatically with the current time
    created_date = models.DateTimeField(default=timezone.now)
    # Hidden from visitors until you approve it
    approved_comment = models.BooleanField(default=False)

    # Mark the comment approved and save it
    def approve(self):
        self.approved_comment = True
        self.save()

    # Show the comment text in the admin
    def __str__(self):
        return self.text