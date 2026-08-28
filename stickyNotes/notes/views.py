from django.shortcuts import render, redirect, get_object_or_404

from .models import notes as NotesModel
from .forms import CreateNoteForm, UpdateNoteForm


def note_list(request):
    notes = NotesModel.objects.all().order_by("-date")

    return render(
        request,
        "notes/note_list.html",
        {"notes": notes}
    )


def note_create(request):
    if request.method == "POST":
        form = CreateNoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = CreateNoteForm()

    return render(
        request,
        "notes/note_form.html",
        {"form": form}
    )


def note_update(request, note_id):
    note = get_object_or_404(
        NotesModel,
        id=note_id
    )

    if request.method == "POST":
        form = UpdateNoteForm(
            request.POST,
            instance=note
        )

        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = UpdateNoteForm(
            instance=note
        )

    return render(
        request,
        "notes/note_form.html",
        {
            "form": form,
            "note": note
        }
    )


def note_delete(request, note_id):
    note = get_object_or_404(
        NotesModel,
        id=note_id
    )

    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    return render(
        request,
        "notes/note_confirm_delete.html",
        {"note": note}
    )