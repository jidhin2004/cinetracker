from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Movie, Review, WatchlistItem
from .forms import MovieForm, ReviewForm, WatchlistItemForm

def movie_list(request):
    movies = Movie.objects.all().order_by('-id')
    return render(request, 'movies/movie_list.html', {'movies': movies})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    reviews = movie.reviews.all().order_by('-created_at')
    in_watchlist = False
    watchlist_item = None
    if request.user.is_authenticated:
        watchlist_item = WatchlistItem.objects.filter(user=request.user, movie=movie).first()
        in_watchlist = watchlist_item is not None
    return render(request, 'movies/movie_detail.html', {
        'movie': movie, 
        'reviews': reviews, 
        'in_watchlist': in_watchlist,
        'watchlist_item': watchlist_item
    })

@login_required
def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm()
    return render(request, 'movies/movie_form.html', {'form': form, 'title': 'Add Movie'})

@login_required
def movie_update(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm(instance=movie)
    return render(request, 'movies/movie_form.html', {'form': form, 'movie': movie, 'title': 'Edit Movie'})

@login_required
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')
    return render(request, 'movies/movie_confirm_delete.html', {'movie': movie})

@login_required
def review_create(request, movie_pk):
    movie = get_object_or_404(Movie, pk=movie_pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.user = request.user
            review.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = ReviewForm()
    return render(request, 'movies/review_form.html', {'form': form, 'movie': movie})

@login_required
def review_delete(request, pk):
    review = get_object_or_404(Review, pk=pk)
    movie_pk = review.movie.pk
    if request.user == review.user or request.user.is_staff:
        if request.method == 'POST':
            review.delete()
            return redirect('movie_detail', pk=movie_pk)
        return render(request, 'movies/review_confirm_delete.html', {'review': review})
    else:
        return redirect('movie_detail', pk=movie_pk)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('movie_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def watchlist_view(request):
    watchlist_items = WatchlistItem.objects.filter(user=request.user).select_related('movie').order_by('-added_at')
    return render(request, 'movies/watchlist.html', {'watchlist_items': watchlist_items})

@login_required
def add_to_watchlist(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    WatchlistItem.objects.get_or_create(user=request.user, movie=movie)
    next_url = request.GET.get('next', 'movie_detail')
    if next_url == 'movie_list':
        return redirect('movie_list')
    return redirect('movie_detail', pk=pk)

@login_required
def remove_from_watchlist(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    WatchlistItem.objects.filter(user=request.user, movie=movie).delete()
    return redirect('watchlist')

@login_required
def edit_watchlist_item(request, pk):
    item = get_object_or_404(WatchlistItem, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WatchlistItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('watchlist')
    else:
        form = WatchlistItemForm(instance=item)
    return render(request, 'movies/watchlist_form.html', {'form': form, 'item': item})
@login_required
def clear_all_movies(request):
    if request.user.is_staff:
        if request.method == 'POST':
            Movie.objects.all().delete()
            return redirect('movie_list')
        return render(request, 'movies/movie_confirm_clear.html')
    return redirect('movie_list')
