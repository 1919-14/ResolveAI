from unittest.mock import patch
from django.test import TestCase
from .models import Ticket

class SubmitTests(TestCase):
    @patch("desk.agent.ChatOpenAI", side_effect=RuntimeError("offline"))
    @patch("desk.agent.embed", return_value=[1.0, 0.0])
    def test_saved_when_llm_down_and_duplicate_flagged(self, *_):
        data = {"text": "There is no water in hostel block B since morning."}
        for _attempt in range(2):
            self.assertEqual(self.client.post("/", data).status_code, 302)
        first, second = Ticket.objects.order_by("pk")
        self.assertTrue(first.needs_manual)
        self.assertEqual(second.duplicate_of, first)

    def test_queue_needs_staff(self):
        self.assertEqual(self.client.get("/queue/").status_code, 302)
