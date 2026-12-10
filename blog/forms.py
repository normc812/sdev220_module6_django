# Import Django's form tools
from django import forms
# Import the model this form saves to
from .models import Post


# A ModelForm builds its fields from the Post model
class PostForm(forms.ModelForm):
    class Meta:
        # Save submissions as Post rows
        model = Post
        # Only show title and text; author and dates are set in the view
        fields = ('title', 'text')