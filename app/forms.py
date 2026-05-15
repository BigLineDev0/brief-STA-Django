from django import forms
from .models import Note, Thematique
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

class NoteForm(forms.ModelForm):
    
    class Meta:
        model = Note
        fields = ("titre", 'description', 'categorie', 'image')
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Maintenance du serveur prod-01'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': "Décrivez l'activité, les étapes réalisées et les résultats obtenus..."
            }),
            'categorie': forms.Select(attrs={
                'class': 'form-select'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            })
        }
        
class CategorieForm(forms.ModelForm):
    
    class Meta:
        model = Thematique
        fields = ['libelle']
        widgets = {
            'libelle': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Bug',
            })
        }
        
        
class RegisterForm(UserCreationForm):

    email = forms.EmailField()

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs.update({

                'class': 'form-control'

            })
            
class CustomLoginForm(AuthenticationForm):

    username = forms.CharField(

        widget=forms.TextInput(
            attrs={
                'class': 'form-control py-3 rounded-4',
                'placeholder': 'Nom utilisateur'
            }
        )

    )

    password = forms.CharField(

        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control py-3 rounded-4',
                'placeholder': 'Mot de passe'
            }
        )

    )
    
