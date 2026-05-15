from django.http import JsonResponse
from django.shortcuts import render

from .models import Note, Thematique
from django.db.models import Count

from django.views.generic import ListView, DetailView, TemplateView, View
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .forms import NoteForm, CategorieForm, RegisterForm
from .utilis import resumer_activite

# Inscrire un utilisateur
class InscriptionCreateView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')
    

class DashboardView(LoginRequiredMixin, TemplateView):

    template_name = 'index.html'

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # TOTAL CATEGORIES
        context['total_categories'] = Thematique.objects.count()

        # TOTAL ACTIVITES
        context['total_activites'] = Note.objects.count()

        # TOTAL UTILISATEURS
        context['total_utilisateurs'] = User.objects.count()

        # 3 ACTIVITES RECENTES
        context['activites_recentes'] = Note.objects.select_related(
            'user',
            'categorie'
        ).order_by('-date_ajout')[:3]

        return context

# Afficher les catégories
class CategorieListView(LoginRequiredMixin, ListView):
    model = Thematique
    template_name = 'categories/liste.html'
    context_object_name = 'categories'
    
    def get_queryset(self):

        return Thematique.objects.annotate(
            total_activites=Count('notes')
        )
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CategorieForm()
        return context
    
    paginate_by = 3
    ordering = ['-date_creation']


# Creer une categorie
class CategorieCreateView(LoginRequiredMixin, CreateView):
    model = Thematique
    form_class = CategorieForm
    success_url = reverse_lazy('liste_categorie')
  
# Modifier une categorie 
class CategorieUpdateView(LoginRequiredMixin, UpdateView):
    model = Thematique
    template_name = 'categories/modifier.html'
    form_class = CategorieForm
    
    def get_success_url(self):
        return reverse('liste_categorie')

# Supprimer une catégorie
class CategorieDeleteView(LoginRequiredMixin, DeleteView):
    model = Thematique
    template_name = 'categories/confirm_suppression.html'
    
    def get_success_url(self):
        return reverse('liste_categorie')
    
    
# Afficher les notes (activités)  
class NoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = 'notes/liste.html'
    context_object_name = 'notes'
    
    paginate_by = 3
    ordering = ['-date_ajout']
    
# Détail d'une note
class NoteDetailView(LoginRequiredMixin, DetailView):
    model = Note
    template_name = 'notes/detail.html'
    context_object_name = 'note'
    
   
# Créer une note 
class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    template_name = 'notes/ajouter.html'
    form_class = NoteForm
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse('liste_note')

# Modifier une note 
class NoteUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Note
    template_name = 'notes/modifier.html'
    form_class = NoteForm
    
    def test_func(self):
        return self.get_object().user == self.request.user
    
    def get_success_url(self):
        return reverse('liste_note')
   
# Supprimer une note  
class NoteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Note
    template_name = 'notes/confirm_supprimer.html'
    
    def test_func(self):
        return self.get_object().user == self.request.user
    
    def get_success_url(self):
        return reverse('liste_note')
    
    
# resumer note avec IA
class GenererResumeView(View):

    def post(self, request, pk):

        note = Note.objects.get(pk=pk)

        resume = resumer_activite(
            note.description
        )

        return JsonResponse({

            'resume': resume

        })