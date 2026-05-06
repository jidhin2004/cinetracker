import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from movies.models import Movie

def update_visuals():
    # Mapping titles to new poster URLs
    visual_updates = {
        "The Godfather": "https://www.themoviedb.org/t/p/w600_and_h900_bestv2/3bhkrj9s1Uu4Y0Z9SSTp9PZ9YI6.jpg",
        "The Prestige": "https://www.themoviedb.org/t/p/w600_and_h900_bestv2/bdN3g80vR8hSnups9973tRR0pCl.jpg",
        "Inception": "https://www.themoviedb.org/t/p/w600_and_h900_bestv2/edv3bs1vYvRLSbrIlhXQw49pZzS.jpg",
        "prestige": "https://www.themoviedb.org/t/p/w600_and_h900_bestv2/bdN3g80vR8hSnups9973tRR0pCl.jpg", # Handling the user's manual entry if it exists
    }
    
    for title, url in visual_updates.items():
        count = Movie.objects.filter(title__iexact=title).update(image_url=url)
        if count:
            print(f"Updated {title} with new poster.")
        else:
            # If not found, created it (optional, but good for completeness)
            if title != "prestige": # avoid lowercase duplicate
                Movie.objects.get_or_create(
                    title=title,
                    defaults={
                        'description': "Legendary cinema masterpiece.",
                        'release_year': 0000, # Will need manual fix or I can guess
                        'image_url': url
                    }
                )
                print(f"Created {title} with new poster.")

if __name__ == '__main__':
    update_visuals()
