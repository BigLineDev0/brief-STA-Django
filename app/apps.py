from django.apps import AppConfig


class AppConfig(AppConfig):
    name = 'app'
    
    def ready(sefl):
        import app.signals
