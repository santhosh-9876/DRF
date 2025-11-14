
from django.contrib import admin
from django.urls import path
from.views import *


urlpatterns = [
    path('mobile/', Mobile_Views.as_view()),
    path('mobile/<int:id>/', Mobile_Views.as_view()),

    path('upcoming/',Upcoming_views.as_view()),
    path('upcoming/<int:pk>/',Upcoming_mobile_views.as_view()),
]