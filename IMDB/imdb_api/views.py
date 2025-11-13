from django.shortcuts import render
from .models import *
from .serializers import *
from .custom_pagination import CustomPagination
from .custom_permission import IsStaffEditorPermission, IsAdminEditorPermission, IsOwnerOnly
# from django.http import 
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.http import JsonResponse
# Create your views here.

from rest_framework.decorators import api_view
from rest_framework.reverse import reverse


@api_view(["GET"])
def api_root(request, format=None):
    return Response(
        {
            "watch-list": reverse("watch-list", request=request, format=format),
            "streams": reverse("stream-platform-list", request=request, format=format),
        })


class WatchListCreateView(generics.ListCreateAPIView):
    queryset= WatchList.objects.all()
    serializer_class= WatchListSerializer

    # custom permissions
    permission_classes= [IsStaffEditorPermission]

    authentication_classes= [JWTAuthentication]

    # custom pagination 
    pagination_class= CustomPagination

    def perform_create(self, serializer):
        serializer.save(user= self.request.user)
    
class WatchListDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset= WatchList.objects.all()
    serializer_class= WatchListSerializer


    # custom permissions
    permission_classes= [IsOwnerOnly]

    authentication_classes= [JWTAuthentication]

    lookup_field= 'slug'

    # custom permissions
    # permission_classes= [IsAuthenticatedOrReadOnly]

    
class StreamPlatformList(generics.ListCreateAPIView):
    queryset= StreamPlatform.objects.all()
    serializer_class= StreamPlatformSerializer

    # custom permissions
    permission_classes= [IsAdminEditorPermission]

    authentication_classes= [JWTAuthentication]

    # custom pagination
    pagination_class= CustomPagination


class StreamPlatformDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset= StreamPlatform.objects.all()
    serializer_class= StreamPlatformSerializer
    lookup_field= 'slug'

    authentication_classes= [JWTAuthentication]

    # custom permissions
    permission_classes= [IsAdminEditorPermission]
    lookup_field= 'slug'

class ReviewListCreateView(generics.ListCreateAPIView):
    queryset= Review.objects.all()
    serializer_class= ReviewSerializer

    # custom permissions
    permission_classes= [IsAuthenticatedOrReadOnly]

    authentication_classes= [JWTAuthentication]

    # custom pagination 
    pagination_class= CustomPagination

    def get_queryset(self):
        slug= self.kwargs['slug']
        watchlist = WatchList.objects.get(slug=slug)
        return Review.objects.filter(watchlist=watchlist)
    
    def perform_create(self, serializer):
        slug= self.kwargs['slug']
        watchlist= WatchList.objects.get(slug= slug)
        user= self.request.user

        existing_review = Review.objects.filter(watchlist=watchlist, user=user)
        if existing_review.exists():
            raise ValidationError("You have already reviewed this movie!")
        

        serializer.save(watchlist=watchlist, user=user) #add user = user if if authenticate

        # update rating after saving
        # reviews= watchlist.reviews.all()
        # watchlist.number_of_reviews= reviews.count()
        # watchlist.avg_rating= reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
        # watchlist.save(update_fields=['avg_rating', 'number_of_reviews'])
        # serializer.save(watchlist=watchlist, user=user)
        # watchlist.update_rating()


class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset= Review.objects.all()
    serializer_class= ReviewSerializer

    # custom permissions
    permission_classes= [IsOwnerOnly, IsAuthenticatedOrReadOnly]

    authentication_classes= [JWTAuthentication]

    # def perform_update(self, serializer):
    #     pk= self.kwargs['pk']
    #     watchlist= WatchList.objects.get(pk=pk)

    #     serializer.save(watchlist=watchlist)












# class StreamPlatformList(APIView):
#     def get(self, request):
#         queryset= StreamPlatform.objects.all()
#         serializer = StreamPlatformSerializer(queryset, many=True)
#         return Response(serializer.data)
    
#     def post(self, request):
#         queryset= StreamPlatform.objects.all()
#         serializer = StreamPlatformSerializer(data= request.data)

#         if serializer.is_valid():
#             serializer.save()

#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# class StreamPlatformDetail(APIView):
#     def get_object(self, pk):
#         try:
#             return StreamPlatform.objects.get(pk=pk)

#         except StreamPlatform.DoesNotExist:
#             return None
        
#     def get(self, request, pk):
#         platform= self.get_object(pk)
#         serializer= StreamPlatformSerializer(platform)
#         return Response(serializer.data)

#     def put(self,request, pk):
#         platform= self.get_object(pk)
#         if not platform:
#             return Response({
#                 'error': 'not found'
#             }, status=status.HTTP_404_NOT_FOUND)
#         serializer= StreamPlatformSerializer(instance= platform, data= request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
#     def delete(self, request, pk):
#         platform= self.get_object(pk)
#         if not platform:
#             return Response({
#                 'error': 'not found'
#             }, status=status.HTTP_404_NOT_FOUND)
        
#         platform.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)