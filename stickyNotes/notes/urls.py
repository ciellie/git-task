from django.urls import path
from . import views


urlpatterns = [
    # READ - Display all notes
    path("", views.note_list, name="note_list"),

    # CREATE - Create a new note
    path("create/", views.note_create, name="note_create"),

    # UPDATE - Update an existing note
    path(
        "update/<int:note_id>/",
        views.note_update,
        name="note_update"
    ),

    # DELETE - Delete an existing note
    path(
        "delete/<int:note_id>/",
        views.note_delete,
        name="note_delete"
    ),
]