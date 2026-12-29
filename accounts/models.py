from django.contrib.auth.models import AbstractUser,UserManager
from django.db import models

from config import settings


class User(AbstractUser):
    username = None

    email = models.EmailField(unique=True)

    USERNAME_FIELD= 'email'

    REQUIRED_FIELDS =[]

    objects = UserManager()

    def __str__(self):
        return self.email

class Worksapces(models.Model):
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
        on_delete= models.CASCADE,
        related_name= 'memberships'
    )

    Worksapces = models.ForeignKey(
        Worksapces,
        on_delete=models.CASCADE,
        related_name='memberships'
    )

    role= models.CharField(
        max_length=50,
        choices= Role.choices,
        default=Role.MEMBER
    )

    created_at= models.DateTimeField(auto_now_add=True)

    class Meta:
        constrains = [
            models.UniqueConstraint(
                fields=['user', 'workspace'],
                name ='unique_user_workspace_membership '
            )
        ]

    def __str__(self):
       return f"{self.user.email} - {self.workspace.name}"