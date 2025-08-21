from rest_framework import viewsets, mixins, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .models import Task
from .serializers import TaskSerializer
from django.shortcuts import render
from django.views import View


class TaskViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    serializer_class = TaskSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(assigned_to=self.request.user).order_by("-created_at")

    def update(self, request, *args, **kwargs):
        task = self.get_object()
        if task.assigned_to != request.user:
            return Response({"detail": "Not allowed"}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        if task.assigned_to != request.user:
            return Response({"detail": "Not allowed"}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)



class LoginFormView(View):
    template_name = "tasks/login.html"

    def get(self, request):
        
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)

        context = {}
        if user:
            
            Token.objects.get_or_create(user=user)
            context["message"] = f"Welcome {user.username}, here are your tasks:"
            context["username"] = user.username
            context["tasks"] = Task.objects.filter(
                assigned_to=user
            ).order_by("-created_at")
        else:
            context["message"] = "Invalid username or password"

        return render(request, self.template_name, context)
