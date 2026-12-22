from django.contrib import admin
from django.urls import path
from desk import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.submit, name="submit"),
    path("track/<uuid:token>/", views.track, name="track"),
    path("queue/", views.queue, name="queue"),
    path("review/<int:pk>/", views.review, name="review"),
]
