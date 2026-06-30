from django.apps import AppConfig

class CloudSideCottageAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cloud_side_cottage'

    def ready(self):
        super().ready()
        # Import and load plugins here
        from .plugin_manage.loader import load_plugins
        load_plugins() 