# URL-Routing: Django-Authentifizierung und geschützte Ausleihfunktionen.
from django.urls import path, include
from lending import views
urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('', views.catalog, name='catalog'),
    path('werkzeug/<int:pk>/reservieren/', views.booking, name='booking'),
    path('meine/', views.mine, name='mine'),
    path('reservation/<int:pk>/storno/', views.cancel, name='cancel'),
    path('depot/', views.depot, name='depot'),
    path('depot/<int:pk>/ausgabe/', views.issue, name='issue'),
    path('depot/<int:pk>/ruecknahme/', views.take_back, name='take_back'),
    path('depot/mitglied/<int:pk>/einfuehrung/', views.introduction, name='introduction'),
    path('depot/werkzeug/<int:pk>/freigabe/', views.release, name='release'),
]
