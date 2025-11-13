from django.urls import path, include
from .views import StreamPlatformList, StreamPlatformDetail, api_root, WatchListCreateView, WatchListDetailView, ReviewListCreateView, ReviewDetailView

urlpatterns = [
    path("watch-list/", WatchListCreateView.as_view(), name="watch-list"),
    path("watch-list/<slug:slug>/", WatchListDetailView.as_view(), name="watch-list-detail"),
    path('stream-platform-list/', StreamPlatformList.as_view(), name='stream-platform-list'),
    path('stream-platform-list/<slug:slug>/', StreamPlatformDetail.as_view()),
    path("watch-list/<slug:slug>/review/", ReviewListCreateView.as_view(), name=""),
    path("watch-list/<slug:slug>/review/<int:pk>/", ReviewDetailView.as_view(), name=""),
    path("", api_root),

]
