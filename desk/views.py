from datetime import timedelta
from django import forms
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import SLA_HOURS, Ticket
from .services import create_ticket

class ComplaintForm(forms.Form):
    text = forms.CharField(min_length=20, max_length=3000, label="What happened?",
                           widget=forms.Textarea(attrs={"rows": 7}))

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["category", "priority", "draft"]
        labels = {"draft": "Reply to student"}

def submit(request):
    form = ComplaintForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        return redirect("track", token=create_ticket(form.cleaned_data["text"]).token)
    return render(request, "submit.html", {"form": form})

def track(request, token):
    return render(request, "track.html", {"t": get_object_or_404(Ticket, token=token)})

@staff_member_required
def queue(request):
    open_tickets = Ticket.objects.filter(approved=False)
    return render(request, "queue.html", {
        "tickets": Ticket.objects.all()[:100],
        "open": open_tickets.count(),
        "overdue": open_tickets.filter(due_at__lt=timezone.now()).count(),
        "by_category": open_tickets.order_by().values("category").annotate(n=Count("id")),
        "now": timezone.now()})

@staff_member_required
def review(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    form = ReviewForm(request.POST or None, instance=ticket)
    if request.method == "POST" and form.is_valid():
        ticket = form.save(commit=False)
        ticket.due_at = ticket.created_at + timedelta(hours=SLA_HOURS[ticket.priority])
        ticket.approved = bool(ticket.draft.strip())
        ticket.save()
        return redirect("queue")
    return render(request, "review.html", {"t": ticket, "form": form})
