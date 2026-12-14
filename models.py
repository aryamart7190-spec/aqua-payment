from django.db import models
from django.utils.text import slugify

class Page(models.Model):
    title=models.CharField(max_length=180)
    slug=models.SlugField(max_length=200,unique=True,blank=True)
    menu_label=models.CharField(max_length=80,blank=True)
    summary=models.CharField(max_length=300,blank=True)
    content=models.TextField()
    image=models.ImageField(upload_to="pages/",blank=True,null=True)
    show_in_menu=models.BooleanField(default=True)
    menu_order=models.PositiveIntegerField(default=0)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["menu_order","title"]
    def save(self,*args,**kwargs):
        if not self.slug: self.slug=slugify(self.title,allow_unicode=True)
        super().save(*args,**kwargs)
    def __str__(self): return self.title

class Event(models.Model):
    title=models.CharField(max_length=180)
    slug=models.SlugField(max_length=200,unique=True,blank=True)
    event_date=models.DateField()
    description=models.TextField(blank=True)
    location=models.CharField(max_length=180,blank=True)
    is_featured=models.BooleanField(default=False)
    class Meta: ordering=["event_date"]
    def save(self,*args,**kwargs):
        if not self.slug: self.slug=slugify(self.title,allow_unicode=True)
        super().save(*args,**kwargs)
    def __str__(self): return f"{self.title} ({self.event_date})"

class MediaItem(models.Model):
    TYPES=[("photo","Photo"),("video","Video"),("audio","Audio")]
    title=models.CharField(max_length=180)
    media_type=models.CharField(max_length=10,choices=TYPES,default="photo")
    file=models.FileField(upload_to="gallery/",blank=True,null=True)
    youtube_url=models.URLField(blank=True)
    caption=models.CharField(max_length=300,blank=True)
    published=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-created_at"]
    def __str__(self): return self.title

class LibraryBook(models.Model):
    title=models.CharField(max_length=180)
    author=models.CharField(max_length=160,blank=True)
    description=models.TextField(blank=True)
    cover=models.ImageField(upload_to="library/covers/",blank=True,null=True)
    pdf_file=models.FileField(upload_to="library/pdfs/")
    is_free=models.BooleanField(default=True)
    published=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["title"]
    def __str__(self): return self.title

class ContactMessage(models.Model):
    name=models.CharField(max_length=120); email=models.EmailField()
    subject=models.CharField(max_length=180); message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True); is_read=models.BooleanField(default=False)
    class Meta: ordering=["-created_at"]
    def __str__(self): return f"{self.name}: {self.subject}"
