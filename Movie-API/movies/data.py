movies = []
next_id = 1

def get_all_movies():
	return movies;
	
def get_movie(movie_id):
	for m in movies :
		if m["id"] == movie_id :
			return m
	return None

def add_movie(m):
	global next_id
	movie = {
	"id" : next_id,
	"movie_name" : m["movie_name"],
	"director" : m["director_name"],
	"rating" : m["rating"],
	"review" : m["review"]
	}
	movies.append(movie)
	next_id = next_id + 1
	return movie

def update_movie(movie,details):
	movie["movie_name"] = details["movie_name"]
	movie["director"] = details["director"]
	movie["rating"] = details["rating"]
	movie ["review"] = details["review"]


def delete_movie(movie_id):
	for m in movies :
		if m["id"] == movie_id :
			movies.remove(m)

def get_rating(movie_id):
	for m in movies:
		if m["id"] == movie_id :
			return m["rating"]
def by_rating(m):
	return m["rating"]

def get_top_movies():
	top = sorted(movies, key=by_rating)
	return top[-5:]
