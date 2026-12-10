# Import Django's form tools
from django import forms
# Import the models this form saves to
from .models import Post, Comment


# A ModelForm builds its fields from the Post model
class PostForm(forms.ModelForm):
    class Meta:
        # Save submissions as Post rows
        model = Post
        # Only show title and text; author and dates are set in the view
        fields = ('title', 'text')
        
# Form visitors use to write a comment
class CommentForm(forms.ModelForm):
    class Meta:
        # Save submissions as Comment rows
        model = Comment
        # Visitors fill in their name and the comment
        fields = ('author', 'text',)        