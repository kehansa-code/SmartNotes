from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Note
from .forms import NoteForm

# REST framework imports
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import NoteSerializer


# ------------------------
# NORMAL DJANGO VIEWS
# ------------------------

def note_list(request):
    search_query = request.GET.get('search', '')

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Note added successfully!")
            return redirect('note_list')
    else:
        form = NoteForm()

    if search_query:
        notes = Note.objects.filter(title__icontains=search_query)
    else:
        notes = Note.objects.all()

    notes = notes.order_by('-created_at')

    return render(request, 'notes/note_list.html', {
        'notes': notes,
        'form': form,
        'search_query': search_query
    })


def edit_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, "✏️ Note updated successfully!")
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/edit_note.html', {
        'form': form
    })


def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.delete()
    messages.success(request, "🗑️ Note deleted successfully!")
    return redirect('note_list')


# ------------------------
# REST API VIEWS (DRF)
# ------------------------

@api_view(['GET', 'POST'])
def note_list_api(request):
    if request.method == 'GET':
        notes = Note.objects.all().order_by('-created_at')
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def note_detail_api(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'GET':
        serializer = NoteSerializer(note)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = NoteSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        note.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
