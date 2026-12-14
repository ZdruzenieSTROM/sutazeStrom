from django.contrib import admin
from django.urls import include, path
from dockerflow.django.views import heartbeat

urlpatterns = [
    path("health/ready", heartbeat, name="health_ready"),
    path('admin/', admin.site.urls),
    path('', include('competition.urls')),
]

handler404 = 'competition.views.view_404'
