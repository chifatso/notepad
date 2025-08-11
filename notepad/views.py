from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Note
from .serializers import NoteSerializer

# Create your views here.
class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        #This method only returns the notes owned by the currently logged in user
        return Note.objects.filter(owner = self.request.user)

    def perform_create(self, serializer):
        #Automatically sets the owner of the note to the currently logged-in user when a new note is created via the API
        serializer.save(owner = self.request.user)
