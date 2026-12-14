from django.urls import path
from . import views
urlpatterns=[path("",views.home,name="home"),path("page/<slug:slug>/",views.page_detail,name="page_detail"),path("urs-events/",views.events,name="events"),path("digital-library/",views.library,name="library"),path("gallery/",views.gallery,name="gallery"),path("live/",views.live,name="live"),path("contact/",views.contact,name="contact"),path("disclaimer/",views.policy,name="policy")]
