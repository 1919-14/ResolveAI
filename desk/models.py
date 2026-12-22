import uuid
from django.db import models
from .embeddings import embed

CATEGORIES = ["Hostel", "Academics", "Fees", "IT", "Infrastructure", "Other"]
SLA_HOURS = {"Low": 120, "Medium": 72, "High": 24, "Urgent": 4}

class Policy(models.Model):
    title = models.CharField(max_length=120)
    body = models.TextField(help_text="Keep each entry to one short topic.")
    embedding = models.JSONField(default=list, editable=False)

    class Meta:
        verbose_name_plural = "policies"

    def save(self, *args, **kwargs):
        self.embedding = embed(f"{self.title}. {self.body}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Ticket(models.Model):
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    text = models.TextField()
    embedding = models.JSONField(default=list, editable=False)
    category = models.CharField(max_length=20, choices=[(c, c) for c in CATEGORIES], default="Other")
    priority = models.CharField(max_length=10, choices=[(p, p) for p in SLA_HOURS], default="Medium")
    reason = models.TextField(blank=True)
    draft = models.TextField(blank=True)
    sources = models.JSONField(default=list)
    duplicate_of = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL)
    needs_manual = models.BooleanField(default=False)
    approved = models.BooleanField(default=False)
    due_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["approved", "due_at"]
