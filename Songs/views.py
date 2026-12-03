from django.shortcuts import render

from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator

from .models import Songsp
# Create your views here.

def home(request):
    searchTerm = request.GET.get('searchSong')
    if searchTerm:
        musics = Songsp.objects.filter(title__icontains=searchTerm)
    else:
        musics = Songsp.objects.all().order_by('title')  # Order by title for consistent display
    
    # Debug: Print the count of music objects and list all titles
    print(f"Total music objects found: {musics.count()}")
    print("All music titles:")
    for music in musics:
        print(f"- {music.title} by {music.artist}")
    
    # Convert to list to ensure all objects are evaluated
    musics_list = list(musics)
    print(f"Converted to list, length: {len(musics_list)}")
    
    return render(request, 'home.html', {'searchTerm': searchTerm, 'musics': musics_list})

# def player (request,Songsp_id):
#     # paginator= Paginator(Songsp.objects.all(),1)
    
#     paginator= Paginator(get_object_or_404(Songsp,pk=Songsp_id),1)
    
    
    
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)
    
#     return render(request,"player.html",{"page_obj":page_obj})



#  movie = get_object_or_404(Movie,pk=movie_id)
#     return render(request, 'detail.html', 
#       {'movie':movie})



def player(request, Songss_id):
    song = get_object_or_404(Songsp, pk=Songss_id)
    return render(request, 'player.html', {'song': song})

def about(request):
    return render(request, 'about.html')

def debug_songs(request):
    """Debug view to check all songs in database"""
    all_songs = Songsp.objects.all()
    song_info = []
    for song in all_songs:
        song_info.append({
            'id': song.id,
            'title': song.title,
            'artist': song.artist,
            'has_image': bool(song.image),
            'has_audio': bool(song.audio_file or song.audio_link)
        })
    
    return render(request, 'debug_songs.html', {
        'total_songs': all_songs.count(),
        'songs': song_info
    })






# def player(request, Songss_id):
#     # Fetch all songs or a filtered queryset (e.g., related to Songss_id if applicable)
#     songs = Songsp.objects.all()  # Or Songsp.objects.filter(some_field=Songss_id) if there's a relationship
#     paginator = Paginator(songs, 1)  # 1 item per page
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)
#     return render(request, 'player.html', {'page_obj': page_obj})