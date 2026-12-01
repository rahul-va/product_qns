from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):

    def has_permission(self, request,view):

        return request.user.is_authenticated and request.user.is_superuser


class IsAuthenticatedUser(BasePermission):

    def has_permission(self, request,view):

        return request.user.is_authenticated