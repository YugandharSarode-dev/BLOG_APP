from django.db import models
from demo_app.model.post import Post
from demo_app.model.users import User

class Comment(models.Model):
    comment_id = models.CharField(max_length=20, blank=True)
    content = models.TextField(max_length=100)
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name="comments")
    post = models.ForeignKey(Post,on_delete=models.CASCADE, related_name="comments")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comment'

    def __str__(self):
        return self.comment_id
