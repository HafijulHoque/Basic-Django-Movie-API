# Movies API (Django REST Framework)

A small REST API to add, view, update, delete and rank movies.
Movies are kept in a Python list in memory, so **all data is lost when the server restarts**.

## Project structure

```
Class_9/
├── manage.py          # starts the server
├── config/
│   ├── settings.py    # installed apps: rest_framework, movies
│   └── urls.py        # sends /movies/... to movies/urls.py
└── movies/
    ├── urls.py        # maps each URL to a view
    ├── views.py       # handles the request, returns a JSON Response
    └── data.py        # the movie list and the functions that change it
```

## How an API call works (who calls whom)

```
Client (browser / Postman / curl)
   │  HTTP request, e.g. GET /movies/top/
   ▼
config/urls.py      path("movies/", include("movies.urls"))
   ▼
movies/urls.py      path("top/", views.get_top_movies)
   ▼
movies/views.py     get_top_movies(request)  ──calls──►  data.get_top_movies()
   ▼                                                       (movies/data.py)
Response(movies)  ◄──returns the list───────────────────────┘
   │  JSON
   ▼
Client
```

1. The client sends a request to a URL.
2. `config/urls.py` sees `movies/` and passes the rest of the URL to `movies/urls.py`.
3. `movies/urls.py` picks the view function for that path.
4. The view (`@api_view` checks the HTTP method) calls a function in `data.py`.
5. `data.py` reads or changes the `movies` list and returns the result.
6. The view wraps it in `Response(...)` and DRF sends it back as JSON.

## Endpoints

| Method | URL                      | View             | What it does                     |
|--------|--------------------------|------------------|----------------------------------|
| GET    | `/movies/`               | `get_all_movies` | List all movies                  |
| POST   | `/movies/add/`           | `add_movie`      | Add a movie (returns 201)        |
| GET    | `/movies/top/`           | `get_top_movies` | 5 highest-rated movies           |
| GET    | `/movies/<id>/`          | `get_movie`      | One movie, or 404                |
| PUT    | `/movies/<id>/update/`   | `update_movie`   | Update a movie, or 404           |
| DELETE | `/movies/<id>/delete/`   | `delete_movie`   | Delete a movie (returns 204)     |

Body for **add** (note the key `director_name`):

```json
{ "movie_name": "Inception", "director_name": "Christopher Nolan", "rating": 9, "review": "Great" }
```

Body for **update** (note the key `director`):

```json
{ "movie_name": "Inception", "director": "Christopher Nolan", "rating": 8.5, "review": "Still great" }
```

Send `rating` as a number, not text, so sorting works.

## How to run the project

From the  folder:

```bash
# 1. Activate the virtual environment
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. (Only if venv is missing) install the packages
pip install django djangorestframework

# 3. Start Django's development server
python manage.py runserver
```

The server runs at `http://127.0.0.1:8000/`. Stop it with `Ctrl + C`.

## How to test with Django's server

### Option 1: In the browser (DRF browsable API)

With the server running, open `http://127.0.0.1:8000/movies/`.
DRF shows a web page for each endpoint.

- Open `http://127.0.0.1:8000/movies/add/`, paste the JSON body in the **Content** box and click **POST**.
- Add a few movies, then open `http://127.0.0.1:8000/movies/top/`.
- Open `http://127.0.0.1:8000/movies/1/update/` to send a **PUT**, or `/movies/1/delete/` to send a **DELETE**.

### Option 2: With curl (in a second terminal)

```bash
# Add
curl -X POST http://127.0.0.1:8000/movies/add/ -H "Content-Type: application/json" \
  -d '{"movie_name":"Inception","director_name":"Nolan","rating":9,"review":"Great"}'

# List all / one / top 5
curl http://127.0.0.1:8000/movies/
curl http://127.0.0.1:8000/movies/1/
curl http://127.0.0.1:8000/movies/top/

# Update
curl -X PUT http://127.0.0.1:8000/movies/1/update/ -H "Content-Type: application/json" \
  -d '{"movie_name":"Inception","director":"Nolan","rating":8.5,"review":"Still great"}'

# Delete
curl -X DELETE http://127.0.0.1:8000/movies/1/delete/
```

Keep the `/` at the end of each URL. Without it, Django redirects and the POST, PUT or DELETE data is lost.
