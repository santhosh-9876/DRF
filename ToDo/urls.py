from.router import *
from django.urls import path,include
from.views import *



urlpatterns = [
    path('', include(library_router.urls)),


     path('institute/', InstituteListCreate.as_view(), name='institute-list'),
    path('institute/<int:pk>/', InstituteRetrieveUpdateDestroy.as_view(), name='institute-detail'),
]