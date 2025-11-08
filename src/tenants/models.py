# tenants/models.py
from django.contrib.auth.models import AbstractUser, PermissionsMixin, UserManager
from django.db import models
from django.utils import timezone
from django_tenants.models import TenantMixin, DomainMixin
from tenant_users.tenants.models import TenantBase, UserProfile
from config.models import BaseModel

class User(AbstractUser, UserProfile, PermissionsMixin):
    username = models.CharField(
        max_length=150,
        unique=True,
        null=True,
        blank=True,
        help_text='Auto-generated from email if blank.',
    )
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    email = models.EmailField(unique=True)

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)
    last_login = models.DateTimeField(null=True, blank=True)

    # Fix M2M clashes
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='tenant_user_groups',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='tenant_user_permissions',
        blank=True,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'user'
        verbose_name_plural = 'users'


class Tenant(TenantBase, BaseModel):
    name = models.CharField(max_length=100)


class Domain(DomainMixin, BaseModel):
    pass
