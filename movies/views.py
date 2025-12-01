from django.shortcuts import render
from .models import Movie
from .serializers import MovieDetailSerializer, MovieSerializer, MovieCreateSerializer, MovieUpdateSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema, extend_schema_view

# Create your views here.

# GENERICS KULLANARAK

@extend_schema_view(
    get = extend_schema(summary="Filmlerin bilgisini getirir", tags=["Movies"]),
    post = extend_schema(summary="Yeni film eklenir", tags=["Movies"])
)
class MovieListAPIView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()

    def get_serializer_class(self):
        
        if self.request.method == 'GET':
            return MovieSerializer
        return MovieCreateSerializer


@extend_schema_view(
    get = extend_schema(summary="Belirli filmin bilgisini getirir", tags=["Movies"]),
    put = extend_schema(summary="Belirli bir filmi günceller", tags=["Movies"]),
    patch = extend_schema(summary="Belirli bir filmi parçalı olarak günceller", tags=["Movies"]),
    delete = extend_schema(summary="Belirli birfilmi siler", tags=["Movies"]),
)
class MovieDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()

    lookup_field = 'id'

    def get_serializer_class(self):
        
        if self.request.method == 'GET':
            return MovieDetailSerializer
        return MovieUpdateSerializer


#API VİEWS KULLANARAK
"""
class MovieListAPIView(APIView):
    def get(self, request):
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many = True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = MovieCreateSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class MovieDetailAPIView(APIView):
    def get_object(self, id):
        try :
            return Movie.objects.get(id = id)
        except Movie.DoesNotExist:
            return None
        
    
    def get(self, request, id):
        movie = self.get_object(id)

        if not movie:
            return Response({'detail' : 'Film bulunamadı'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = MovieDetailSerializer(movie)
        return Response(serializer.data)
    
    
    def put(self, request, id):
        movie = self.get_object(id)

        if not movie:
            return Response({'detail' : 'Film bulunamadı'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = MovieUpdateSerializer(movie, data= request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({'detail' : 'Film başarıyla güncellendi'}, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def patch(self, request, id):
        movie = self.get_object(id)
        if not movie:
            return Response({'detail': 'Film bulunamadı.'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = MovieUpdateSerializer(movie, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self, request, id):
        movie = self.get_object(id)

        if not movie:
            return Response({'detail' : 'Film bulunamadı'}, status=status.HTTP_404_NOT_FOUND)
        
        movie.delete()

        return Response({'detail' : 'Film başarıyla silindi'}, status=status.HTTP_204_NO_CONTENT)
"""




# Decorator Kullanarak
"""
@api_view(['GET', 'POST'])
def movies(request):
    if request.method == 'GET':
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many = True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = MovieCreateSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def movie_details(request, id):
    try:
        movie = Movie.objects.get(id = id)
    except Movie.DoesNotExist:
        return Response({'detail' : 'Film bulunamadı.'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = MovieDetailSerializer(movie)
        return Response(serializer.data)
    
    elif request.method in ['PUT', 'PATCH']:
    
        partial = request.method == 'PATCH'
        serializer = MovieUpdateSerializer(movie, data = request.data, partial = partial)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        movie.delete()
        return Response({'detail' : 'Film başarıyla silindi'}, status=status.HTTP_204_NO_CONTENT)
"""

