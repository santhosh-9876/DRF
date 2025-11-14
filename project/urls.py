
from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('Authentication/',include('Authentication.urls')),
    path('Todo/', include('ToDo.urls')),
    path('mobile/',include('MobileApp.urls'))
]
