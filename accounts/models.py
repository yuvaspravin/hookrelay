from django.contrib.auth.models import AbstractUser,BaseUserManager
from django.db import models

from django.conf import settings


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email=self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active',True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        return self.create_user(email,password, **extra_fields)

class User(AbstractUser):
    username = None

    email = models.EmailField(unique=True)

    USERNAME_FIELD= 'email'

    REQUIRED_FIELDS =[]

    objects = UserManager()

    def __str__(self):
        return self.email

class Workspace(models.Model):
    name = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Membership(models.Model):
    class Role(models.TextChoices):
        OWNER = 'owner', 'Owner'
        MEMBER = 'member', 'Member'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='memberships'
    )

    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='memberships'
    )

    role= models.CharField(
        max_length=20,
        choices= Role.choices,
        default=Role.MEMBER
    )

    created_at= models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'workspace'],
                name ='unique_user_workspace_membership'
            )
        ]

    def __str__(self):
       return f"{self.user.email} - {self.workspace.name}"

    
class APIKey(models.Model):

    workspace=models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='api_keys'
    )
    prefix= models.CharField(max_length=20)
    key_hash= models.CharField(max_length=255, unique=True)
    revoked_at=models.DateTimeField(null=True, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'API Key:{self.prefix}'