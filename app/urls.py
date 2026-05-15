from django.urls import path
from .views import CategorieListView, CategorieCreateView, CategorieUpdateView, CategorieDeleteView, NoteListView, NoteDetailView, NoteCreateView, NoteUpdateView, NoteDeleteView, DashboardView, InscriptionCreateView, CustomLoginView
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', DashboardView.as_view(), name='home'),
    
    path('accounts/register', InscriptionCreateView.as_view(), name='register'),
    path('accounts/login', CustomLoginView.as_view(), name='login'),
    
    path('categories', CategorieListView.as_view(), name='liste_categorie'),
    path('categories/ajouter', CategorieCreateView.as_view(), name='ajouter_categorie'),
    path('categories/<int:pk>/modifier', CategorieUpdateView.as_view(), name='modifier_categorie'),
    path('categories/<int:pk>/supprimer', CategorieDeleteView.as_view(), name='supprimer_categorie'),
    
    path('notes', NoteListView.as_view(), name='liste_note'),
    path('notes/<int:pk>/detail', NoteDetailView.as_view(), name='detail_note'),
    path('notes/ajouter', NoteCreateView.as_view(), name='ajouter_note'),
    path('notes/<int:pk>/modifier', NoteUpdateView.as_view(), name='modifier_note'),
    path('notes/<int:pk>/supprimer', NoteDeleteView.as_view(), name='supprimer_note'),
    
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
