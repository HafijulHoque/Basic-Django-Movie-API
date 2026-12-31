from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from movies import data

@api_view(["GET"])
def get_all_movies(request):
	movies = data.get_all_movies()
	return Response(movies)

@api_view(["POST"])
def add_movie(request):
		movie = data.add_movie(request.data)
		return Response(movie,status=201)

@api_view(["GET"])
def get_movie(request, id):
    movie = data.get_movie(id)

    if movie is None:
        return Response({"error": "Movie not found"}, status=404)

    return Response(movie)


@api_view(["PUT"])
def update_movie(request, id):
    movie = data.get_movie(id)

    if movie is None:
        return Response({"error": "Movie not found"}, status=404)

    data.update_movie(movie, request.data)
    return Response(movie)


@api_view(["DELETE"])
def delete_movie(request, id):
    movie = data.get_movie(id)

    if movie is None:
        return Response({"error": "Movie not found"}, status=404)

    data.delete_movie(id)
    return Response(status=204)


@api_view(["GET"])
def get_top_movies(request):
    movies = data.get_top_movies()
    return Response(movies)

