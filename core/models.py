from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class CustomUserManager(BaseUserManager):
    # (как в предыдущем примере)

class User(AbstractBaseUser):
    # (как в предыдущем примере)

class Role(models.Model):
    # (как в предыдущем примере)

class BusinessElement(models.Model):
    # (как в предыдущем примере)

class AccessRoleRule(models.Model):
    # (как в предыдущем примере)
