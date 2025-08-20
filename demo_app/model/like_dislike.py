from django.db import models

from demo_app.model.post import Post
from demo_app.model.users import User

class LikeDislike(models.Model):
    like_dislike_id = models.CharField(max_length=20, unique=True)
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name="votes")
    post = models.ForeignKey(Post,on_delete=models.CASCADE, related_name="votes")
    VOTE_CHOICES = ((True, 'Like'),(False, 'Dislike'),)
    vote = models.BooleanField(choices=VOTE_CHOICES)

    class Meta:
        db_table = 'like_dislike'

    def __str__(self):
        return f"{'Like' if self.vote else 'Dislike'} by {self.author}"
