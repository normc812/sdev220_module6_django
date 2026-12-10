# Import Django's admin tools
from django.contrib import admin
# Import both models from this app
from .models import Post, Comment

# Register Post so it appears in the /admin/ site
admin.site.register(Post)

# Register Comment so it appears in the /admin/ site
admin.site.register(Comment)