from django.core.management.base import BaseCommand
from desk.models import Policy

SAMPLES = {
    "Hostel water and power": "Report outages to the hostel warden. Electrical hazards are handled immediately.",
    "Fee refunds": "Refund requests need the fee receipt and are reviewed by the accounts office.",
    "Wi-Fi and lab systems": "The IT cell handles network and lab computer faults. Include the room number.",
    "Exam and attendance": "Attendance corrections go to the subject faculty, then the department head.",
}

class Command(BaseCommand):
    help = "Load made-up sample policies"
    def handle(self, *args, **options):
        for title, body in SAMPLES.items():
            Policy.objects.get_or_create(title=title, defaults={"body": body})
        self.stdout.write("Sample policies loaded")
