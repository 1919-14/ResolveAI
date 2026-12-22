from datetime import timedelta
from django.utils import timezone
from .agent import pipeline
from .models import SLA_HOURS, Ticket

def create_ticket(text):
    state = pipeline.invoke({"text": text})
    result = state["result"]
    priority = result.get("priority", "Medium")
    return Ticket.objects.create(
        text=text, embedding=state["embedding"], duplicate_of_id=state["duplicate_id"],
        sources=[p["title"] for p in state["policies"]], needs_manual=not result,
        due_at=timezone.now() + timedelta(hours=SLA_HOURS[priority]), **result)
