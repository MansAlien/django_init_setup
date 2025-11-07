from django.contrib import admin


class BaseModelAdmin(admin.ModelAdmin):
    """
    Custom model admin class to handle the 'BaseModel'.
    """

    readonly_fields = ["created_at", "updated_at"]
