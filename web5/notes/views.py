from django.shortcuts import render, redirect, get_object_or_404
from .models import Note


# Показываем список всех заметок
def note_list(request):
    notes = Note.objects.all().order_by("-created_at")
    return render(request, "notes/note_list.html", {"notes": notes})


# Показываем одну выбранную заметку
def note_detail(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    return render(request, "notes/note_detail.html", {"note": note})


# Создаём новую заметку
def note_create(request):
    if request.method == "POST":
        title = request.POST.get("title", "")
        content = request.POST.get("content", "")

        # Сохраняем заметку в базу данных
        Note.objects.create(title=title, content=content)

        # После создания возвращаемся к списку заметок
        return redirect("note_list")

    return render(request, "notes/note_create.html")
