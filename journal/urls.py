from django.urls import path
from . import views

app_name="journal"
urlpatterns=[
    path('',views.index,name="index"),
    path('search',views.search,name="search"),    
    path('new',views.new_entry,name="new"),
    path('<str:title>/edit',views.edit_entry, name="edit"),
    path('random', views.random_entry, name="random"),
    path('<str:title>',views.entry, name="entry")
]   