from django.urls import re_path,path
from django.conf.urls import include 
from django.conf import settings

from demo_app.views.comment_view import CommentView
from demo_app.views.like_dislike_view import LikeDislikeView
from demo_app.views.post_view import BlogView
from demo_app.views.user import UserView
from .views.login import LoginViewSet
from .views.forget_password import ForgotPasswordView
from .views.verify_otp import VerifyPasswordView
from .views.reset_password import ResetPasswordView
from .views.logout import LogoutView
from .views.user_impersonate import ImpersonateView
from .views.login_verify_otp import LoginVerifyView

""" User login/ add/ logout profile urls"""
urlpatterns = [
    re_path(r'^login/$', LoginViewSet.as_view()),
    re_path(r'^logout/$', LogoutView.as_view()),
]

""" User forget_password/ verify_otp/ reset_password/ profile urls"""
urlpatterns += [
    re_path(r'^forget_password/$', ForgotPasswordView.as_view()),
    re_path(r'^verify_otp/$', VerifyPasswordView.as_view()),
    re_path(r'^reset_password/$', ResetPasswordView.as_view()),
]

""" User impersonate"""
urlpatterns += [
    re_path(r'^user-impersonate/(?P<id>.+)/$', ImpersonateView.as_view({'get': 'retrieve'})),
]

""" login-verify-otp"""
urlpatterns += [
    re_path(r'^login-verify-otp/$', LoginVerifyView.as_view({'get': 'retrieve'})),
]

        

from .views.student import StudentView

''' Student '''
urlpatterns += [
    re_path(r'^student/$', StudentView.as_view({'get': 'list', 'post': 'create', 'put': 'partial_update', 'delete': 'bulk_delete'})),
    re_path(r'^student/(?P<id>.+)/$', StudentView.as_view({'get': 'retrieve', 'delete': 'delete'})),
]


from .views.products import ProductsView

''' Products '''
urlpatterns += [
    re_path(r'^products/$', ProductsView.as_view({'get': 'list', 'post': 'create'})),
    re_path(r'^products/(?P<id>.+)/$', ProductsView.as_view({'get': 'retrieve' , 'put': 'partial_update', 'delete': 'bulk_delete', 'delete': 'delete'})),
]
           
  
'''Users'''
urlpatterns += [
    path('register/', UserView.as_view({'post': 'create'}), name='register'),
    path('update/<int:id>/', UserView.as_view({'put': 'update'}), name='update'),
    path('list/', UserView.as_view({'get': 'list'}), name='me'),
    path('delete/', UserView.as_view({'delete': 'delete'}), name='delete'),
    path('login/', LoginViewSet.as_view(), name='login')
]

'''Posts'''
urlpatterns += [
    path('registerpost/', BlogView.as_view({'post': 'create'}), name='registerpost'),
    path('updatepost/<int:id>/', BlogView.as_view({'put': 'update'}), name='updatepost'),
    path('listpost/', BlogView.as_view({'get': 'list'}), name='listpost'),
    path('deletepost/<int:id>/', BlogView.as_view({'delete': 'delete'}), name='deletepost'),
]

'''Comments'''
urlpatterns += [
    path('registercomment/', CommentView.as_view({'post': 'create'}), name='registercomment'),
    path('listcomment/', CommentView.as_view({'get': 'list'}), name='listcomment'),
    path('deletecomment/<int:id>/', CommentView.as_view({'delete': 'delete'}), name='deletecomment'),
]

'''LikeDislike'''
urlpatterns += [
    path('vote/', LikeDislikeView.as_view({'post': 'create'}), name='vote'),
    path('vote/count/', LikeDislikeView.as_view({'get': 'votes'}), name='vote-count')
]