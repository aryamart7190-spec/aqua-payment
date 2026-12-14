from django.conf import settings
from django.contrib import messages
from django.shortcuts import render,get_object_or_404,redirect
from django.utils import timezone
from .models import Page,Event,MediaItem,LibraryBook
from .forms import ContactForm
def home(request):
    return render(request,"core/home.html",{
        "events":Event.objects.filter(event_date__gte=timezone.localdate())[:4],
        "books":LibraryBook.objects.filter(published=True)[:4],
        "shortcuts":[
            ("🕌","जियारत मुबारक","Ziyarat Guide","/page/ziyarat-guide/"),
            ("📖","हयाते मुबारक","Life & Teachings","/page/hayat/"),
            ("🤲","तालीमात / दुआ / अमल","Teachings & Duas","/page/talimat-dua-amal/"),
            ("📅","कैलेंडर / उर्स","Events","/urs-events/"),
            ("📚","Digital Library","Books & PDF","/digital-library/"),
            ("🖼️","Gallery","Photos & Videos","/gallery/"),
        ],
        "live_url":settings.YOUTUBE_LIVE_URL
    })
def page_detail(request,slug):
    return render(request,"core/page_detail.html",{"page":get_object_or_404(Page,slug=slug)})
def events(request): return render(request,"core/events.html",{"events":Event.objects.all()})
def library(request): return render(request,"core/library.html",{"books":LibraryBook.objects.filter(published=True)})
def gallery(request): return render(request,"core/gallery.html",{"items":MediaItem.objects.filter(published=True)})
def live(request): return render(request,"core/live.html",{"live_url":settings.YOUTUBE_LIVE_URL})
def contact(request):
    form=ContactForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        form.save(); messages.success(request,"आपका संदेश प्राप्त हुआ। धन्यवाद!"); return redirect("contact")
    return render(request,"core/contact.html",{"form":form})
def policy(request): return render(request,"core/policy.html")
