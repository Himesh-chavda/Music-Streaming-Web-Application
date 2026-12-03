

from django.db import models

# Create your models here.


class Songsp(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    image = models.ImageField(upload_to='songs/images/', blank=True, null=True)
    audio_file = models.FileField(blank=True, null=True, upload_to='songs/song/')
    audio_link = models.CharField(max_length=200, blank=True, null=True)
    duration = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.title
    
    def get_image_url(self):
        """Return image URL or None if no image"""
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        return None
    
    def has_image(self):
        """Check if song has an image"""
        return bool(self.image)
    
    class Meta:
        verbose_name = "Song"
        verbose_name_plural = "Songs"











# class Song(models.Model):
#     title= models.TextField()
#     artist= models.TextField()
#     image= models.ImageField()
#     audio_file = models.FileField(blank=True,null=True)
#     audio_link = models.CharField(max_length=200,blank=True,null=True)
#     duration=models.CharField(max_length=20)
#     paginate_by = 2

#     def __str__(self):
#         return self.title
    
# class Album(models.Model):
#     title= models.TextField()
#     artist= models.TextField()
#     image= models.ImageField()
#     audio_file = models.FileField(blank=True,null=True)
#     audio_link = models.CharField(max_length=200,blank=True,null=True)
#     duration=models.CharField(max_length=20)
#     paginate_by = 2
#     def __str__(self):
#         return self.title   

# class Artist(models.Model):
#     name= models.TextField()
#     image= models.ImageField()
#     bio= models.TextField()
#     paginate_by = 2
#     def __str__(self):
#         return self.name