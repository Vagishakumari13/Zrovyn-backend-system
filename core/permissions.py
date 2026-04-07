from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_staff


class IsActive(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_active


class IsAnalystOrHigher(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_staff


class IsViewerOrHigher(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated


class CanCreateRecords(BasePermission):
    def has_permission(self, request, view):
        return request.method == "POST"


class CanUpdateRecords(BasePermission):
    def has_permission(self, request, view):
        return request.method in ["PUT", "PATCH"]


class CanDeleteRecords(BasePermission):
    def has_permission(self, request, view):
        return request.method == "DELETE"