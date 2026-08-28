from django.test import TestCase
from django.urls import reverse

from .models import notes


class StickyNotesTests(TestCase):

    def setUp(self):
        self.note = notes.objects.create(
            title="Test Note",
            content="This is a test note."
        )

    def test_create_note(self):
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "New Note",
                "content": "New note content"
            }
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            notes.objects.filter(
                title="New Note"
            ).exists()
        )

    def test_view_notes(self):
        response = self.client.get(
            reverse("note_list")
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertContains(
            response,
            "Test Note"
        )

        self.assertContains(
            response,
            "This is a test note."
        )

    def test_update_note(self):
        response = self.client.post(
            reverse(
                "note_update",
                args=[self.note.id]
            ),
            {
                "title": "Updated Note",
                "content": "Updated content"
            }
        )

        self.assertEqual(
            response.status_code,
            302
        )

        self.note.refresh_from_db()

        self.assertEqual(
            self.note.title,
            "Updated Note"
        )

        self.assertEqual(
            self.note.content,
            "Updated content"
        )

    def test_delete_note(self):
        response = self.client.post(
            reverse(
                "note_delete",
                args=[self.note.id]
            )
        )

        self.assertEqual(
            response.status_code,
            302
        )

        self.assertFalse(
            notes.objects.filter(
                id=self.note.id
            ).exists()
        )