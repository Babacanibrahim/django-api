from rest_framework import serializers
from .models import Movie

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields =['id', 'title', 'duration', 'description']


class MovieDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"

class MovieCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        exclude = ['id','created_at']


    def validate_title(self,value):
        if not value.strip():
            raise serializers.ValidationError("Film başlığı boş olamaz")
        
        if len(value) < 3 or len(value)>100:
            raise serializers.ValidationError("Film başlığı 3 ile 100 arasında olmalıdır.")       
        return value
    
    def validate_duration(self, value):
        if value is not None and value > 500:
            raise serializers.ValidationError("Süre uzunluğu 500 dakikadan fazla olamaz")
        return value
    
    def validate(self, attrs):
        category = attrs.get("category")
        duration = attrs.get("duration")
        rating = attrs.get("rating")

        if category == "documentary" and duration is None:
            raise serializers.ValidationError("Belgesellerin uzunluğu zorunlu alandır")
        
        if category == "series" and (rating > 10 or rating < 0):
            raise serializers.ValidationError("Dizilerin ratingi 0 ile 10 arasında olmalıdır.")
        
        return attrs
    
class MovieUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        exclude = ['id','created_at']


    def validate_title(self,value):
        if not value.strip():
            raise serializers.ValidationError("Film başlığı boş olamaz")
        
        if len(value) < 3 or len(value)>100:
            raise serializers.ValidationError("Film başlığı 3 ile 100 arasında olmalıdır.")       
        return value
    
    def validate_duration(self, value):
        if value is not None and value > 500:
            raise serializers.ValidationError("Süre uzunluğu 500 dakikadan fazla olamaz")
        return value
    
    def validate(self, attrs):
        category = attrs.get("category")
        duration = attrs.get("duration")
        rating = attrs.get("rating")

        if category == "documentary" and duration is None:
            raise serializers.ValidationError("Belgesellerin uzunluğu zorunlu alandır")
        
        if category == "series" and (rating > 10 or rating < 0):
            raise serializers.ValidationError("Dizilerin ratingi 0 ile 10 arasında olmalıdır.")
        
        return attrs