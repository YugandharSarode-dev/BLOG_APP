from django.db import transaction
from django.db.models import Q
from oauth2_provider.contrib.rest_framework import OAuth2Authentication
from rest_framework.permissions import IsAuthenticated

from utility.response import ApiResponse
from utility.utils import MultipleFieldPKModelMixin, CreateRetrieveUpdateViewSet, get_pagination_resp, get_serielizer_error

from demo_app.model.comment import Comment  
from demo_app.serializers.comment_serializer import CommentSerializer  


class CommentView(MultipleFieldPKModelMixin, CreateRetrieveUpdateViewSet, ApiResponse):
    serializer_class = CommentSerializer
    singular_name = 'Comment'
    model_class = Comment.objects
    permission_classes = [IsAuthenticated]
    authentication_classes = [OAuth2Authentication]

    search_fields = ['id', 'content']

    def get_object(self):
        try:
            pk = self.kwargs.get('id')
            return self.model_class.filter(pk=pk, author=self.request.user).first()
        except:
            return None

    ##########  CREATE API #############################
    @transaction.atomic()
    def create(self, request, *args, **kwargs):
        """Logged-in user can comment on a post"""
        sp1 = transaction.savepoint()
        try:
            req_data = request.data.copy()
            req_data['author'] = request.user.id  
            
            serializer = self.serializer_class(data=req_data)
            if serializer.is_valid():
                serializer.save()
                transaction.savepoint_commit(sp1)
                return ApiResponse.response_created(self, data=serializer.data, message=self.singular_name + ' created successfully.')

            error_resp = get_serielizer_error(serializer)
            transaction.savepoint_rollback(sp1)
            return ApiResponse.response_bad_request(self, message=error_resp)

        except Exception as e:
            transaction.savepoint_rollback(sp1)
            return ApiResponse.response_internal_server_error(self, message=[str(e)])

    ##########  LIST API #############################              
    def list(self, request, *args, **kwargs):
        """List comments for a specific post"""
        try:
            post_param = request.query_params.get('post')  
            queryset = self.model_class.filter(post_id=post_param)

            # Keyword search
            keyword = request.query_params.get('keyword')
            if keyword:
                queryset = queryset.filter(content__icontains=keyword)

            response_data = [self.transform_single(obj) for obj in queryset]
            paginated_data = get_pagination_resp(response_data, request)
            return ApiResponse.response_ok(self, data=paginated_data)

        except Exception as e:
            return ApiResponse.response_internal_server_error(self, message=[str(e)])

    ##########  DELETE API #############################
    def delete(self, request, *args, **kwargs):
        """Delete comment if it belongs to logged-in user"""
        try:
            instance = self.get_object()
            if not instance:
                return ApiResponse.response_not_found(self, message=self.singular_name + ' not found')

            instance.delete()
            return ApiResponse.response_ok(self, message=self.singular_name + ' deleted')

        except Exception as e:
            return ApiResponse.response_internal_server_error(self, message=[str(e)])

    def transform_single(self, instance):
        """Transform single Comment record into response dict"""
        return {
            'comment_id': instance.id,
            'content': instance.content,
            'author': instance.author.username,  
            'post_id': instance.post.id,
            'created_at': instance.created_at
        }
