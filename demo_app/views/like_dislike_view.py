from oauth2_provider.contrib.rest_framework import OAuth2Authentication
from rest_framework.permissions import IsAuthenticated
from utility.response import ApiResponse
from demo_app.model.like_dislike import LikeDislike
from utility.utils import CreateRetrieveUpdateViewSet, MultipleFieldPKModelMixin


class LikeDislikeView(MultipleFieldPKModelMixin,CreateRetrieveUpdateViewSet,ApiResponse):
    permission_classes = [IsAuthenticated]
    authentication_classes = [OAuth2Authentication]

    def create(self, request, *args, **kwargs):
        """ Like/Dislike for logged-in user"""
        try:
            user = request.user
            post_param = request.data.get('post_id')
            is_like = request.data.get('is_like')

            if post_param is None or is_like is None:
                return ApiResponse.response_bad_request(self, message='post_id and is_like are required.')

            existing = LikeDislike.objects.filter(post_id=post_param, author=user).first()

            if existing:
                if existing.vote == is_like:
                    existing.delete()  
                    return ApiResponse.response_ok(self, message='Disliked')
                else:
                    existing.vote = is_like
                    existing.save()
                    return ApiResponse.response_ok(self, message='Liked')
            else:
                LikeDislike.objects.create(post_id=post_param, author=user, vote=is_like)
                return ApiResponse.response_created(self, message='Liked')

        except Exception as e:
            return ApiResponse.response_internal_server_error(self, message=[str(e)])
        
