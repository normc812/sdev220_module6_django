# Import Django's admin tools
from django.contrib import admin
# Import the Post model from this app
from .models import Post

# Register Post so it appears in the /admin/ site
admin.site.register(Post)