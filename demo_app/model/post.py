from django.db import models

from demo_app.model.users import User

class Post(models.Model):
    post_id = models.CharField(max_length=20, unique=True, blank=True)
    title  = models.CharField(max_length=20)
    content = models.TextField()
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'post'

    def __str__(self):
        return str(self.title)
