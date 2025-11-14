from rest_framework.permissions import BasePermission
from .models import BusinessElement, AccessRoleRule

class HasBusinessPermission(BasePermission):
    def has_permission(self, request, view):
        business_name = getattr(view, 'business_element', None)
        if not business_name:
            return False
        if not request.user or not request.user.is_authenticated:
            return False
        element = BusinessElement.objects.get(name=business_name)
        rules = AccessRoleRule.objects.filter(role__in=request.user.roles.all(), business_element=element)
        return any(rule.can_read for rule in rules)
