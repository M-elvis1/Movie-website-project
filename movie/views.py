from django.shortcuts import render, redirect, get_list_or_404
from .models import Movie

# Create your views here.

# To display data on home page
def home(request):
    return render(request, 'home.html')

# Add movie from database
def movie_list(request):
    movies = Movie.objects.all()
    data = {
        'movies': movies
    }
    return render(request, 'movie_list.html', data)

# Add data from front end
def add(request):
    if request.method == "POST":
        title = request.POST.get('title')
        director = request.POST.get('director')
        description = request.POST.get('description')
        rating = request.POST.get('rating')

        Movie.objects.create(
            title=title,
            director=director,
            description=description,
            rating=rating,
        )
        
        # redirect to the named url pattern instead of template name
        return redirect('movie_list')
    return render(request, 'add.html')