from rest_framework import serializers
from .models import StreamPlatform, WatchList, Review

class ReviewSerializer(serializers.ModelSerializer):
    user= serializers.StringRelatedField(source= 'user.username', read_only= True)
    class Meta:
        model= Review
        # fields= '__all__'
        exclude= ['watchlist']
        read_only_fields= ['user']
        
class WatchListSerializer(serializers.ModelSerializer):
    # user= serializers.SerializerMethodField(source= 'user.username', read_only= True)
    review= ReviewSerializer(many=True, read_only= True)
    avg_rating= serializers.FloatField(read_only= True)
    number_of_reviews= serializers.IntegerField(read_only= True)
    class Meta:
        model= WatchList
        # exclude= ['created']
        fields= '__all__'
        # exclude= ['slug']
        read_only_fields= ['user', 'slug', 'created']


class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist= WatchListSerializer(many= True, read_only= True)
    class Meta:
        model= StreamPlatform
        # fields= '__all__'
        exclude= ['slug']


    def validate(self, data):
        platform= StreamPlatform.objects.filter(name= data['name'])
        print(platform)
        if platform.exists():
            raise serializers.ValidationError('this platform already exits')
        return data
    