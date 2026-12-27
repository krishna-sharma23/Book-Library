from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'members'

urlpatterns = [
    path('members/', views.members, name='members'),
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('book/<int:book_id>/', views.load_book, name='load_book'),
    path('book/<int:book_id>/download/', views.download_book, name='download_book'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)