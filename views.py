from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_GET

from core.permissions import admin_required

from .forms import TicketForm, ReplyForm, StaffReplyForm, RefundChatForm
from .models import Ticket, Reply


def is_admin(user):
    return user.is_active and (user.is_superuser or (
        user.is_staff and getattr(getattr(user, "profile", None), "role", "") == "admin"
    ))


@login_required
@require_http_methods(["GET", "POST"])
def inbox(request):
    if not request.user.is_active:
        raise PermissionDenied
    if is_admin(request.user):
        return redirect("support_admin")
    form = TicketForm(request.POST if request.method == "POST" else None, request.FILES if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        ticket = form.save(commit=False)
        ticket.owner = request.user
        ticket.save()
        messages.success(request, "Your support ticket has been created.")
        return redirect("support_detail", pk=ticket.pk)
    tickets = Ticket.objects.filter(owner=request.user).defer("screenshot")
    page = Paginator(tickets, 15).get_page(request.GET.get("page"))
    return render(request, "support/inbox.html", {"form": form, "page": page})


@login_required
@require_http_methods(["GET", "POST"])
def detail(request, pk):
    if not request.user.is_active:
        raise PermissionDenied
    if is_admin(request.user):
        return redirect("support_admin_detail", pk=pk)
    ticket = get_object_or_404(Ticket.objects.defer("screenshot"), pk=pk, owner=request.user)
    form = ReplyForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            locked = get_object_or_404(Ticket.objects.select_for_update().defer("screenshot"), pk=pk, owner=request.user)
            if locked.status == Ticket.Status.CLOSED:
                messages.error(request, "This ticket is closed. Please create a new ticket.")
                return redirect("support_detail", pk=pk)
            Reply.objects.create(ticket=locked, author=request.user, body=form.cleaned_data["body"])
            if locked.status == Ticket.Status.RESOLVED:
                locked.status = Ticket.Status.OPEN
            locked.save(update_fields=["status", "updated_at"])
        messages.success(request, "Reply sent.")
        return redirect("support_detail", pk=pk)
    return render(request, "support/detail.html", {"ticket": ticket, "form": form, "staff": False})


@admin_required
@require_GET
def admin_inbox(request):
    tickets = Ticket.objects.select_related("owner").defer("screenshot")
    status = request.GET.get("status", "")
    if status in Ticket.Status.values:
        tickets = tickets.filter(status=status)
    else:
        status = ""
    page = Paginator(tickets, 20).get_page(request.GET.get("page"))
    return render(request, "support/admin_inbox.html", {
        "page": page, "status": status, "statuses": Ticket.Status.choices,
    })


@admin_required
@require_http_methods(["GET", "POST"])
def admin_detail(request, pk):
    ticket = get_object_or_404(Ticket.objects.select_related("owner").defer("screenshot"), pk=pk)
    form = StaffReplyForm(request.POST if request.method == "POST" else None, initial={"status": ticket.status})
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            locked = get_object_or_404(Ticket.objects.select_for_update().defer("screenshot"), pk=pk)
            body = form.cleaned_data["body"]
            if body:
                Reply.objects.create(ticket=locked, author=request.user, body=body, is_support=True)
            locked.status = form.cleaned_data["status"]
            locked.save(update_fields=["status", "updated_at"])
        messages.success(request, "Ticket updated.")
        return redirect("support_admin_detail", pk=pk)
    return render(request, "support/detail.html", {"ticket": ticket, "form": form, "staff": True})


@login_required
@require_GET
def attachment(request, pk):
    if not request.user.is_active:
        raise PermissionDenied
    tickets = Ticket.objects.all()
    if not is_admin(request.user):
        tickets = tickets.filter(owner=request.user)
    ticket = get_object_or_404(tickets, pk=pk)
    if not ticket.screenshot or ticket.screenshot_type not in ("image/png", "image/jpeg"):
        from django.http import Http404
        raise Http404
    suffix = "png" if ticket.screenshot_type == "image/png" else "jpg"
    response = HttpResponse(bytes(ticket.screenshot), content_type=ticket.screenshot_type)
    response["Content-Disposition"] = f'attachment; filename="ticket-{pk}.{suffix}"'
    response["Cache-Control"] = "private, no-store"
    response["X-Content-Type-Options"] = "nosniff"
    return response


@login_required
@require_http_methods(["GET", "POST"])
def refund_chat(request):
    if not request.user.is_active:
        raise PermissionDenied
    if is_admin(request.user):
        return redirect("support_admin")
    form = RefundChatForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            ticket = Ticket.objects.create(
                owner=request.user, category=Ticket.Category.BILLING,
                subject="Refund request",
                description="Refund requested: " + form.cleaned_data["request_text"] +
                    "\n\nReason: " + form.cleaned_data["reason"],
            )
            Reply.objects.create(ticket=ticket, author=None, is_support=True,
                body="Your refund request has been recorded for staff review. "
                     "No refund has been initiated yet. If approved, the return will be "
                     "processed via the original payment method where supported. "
                     "The amount and timeframe will be confirmed after review.")
        return redirect("support_detail", pk=ticket.pk)
    return render(request, "support/refund_chat.html", {"form": form})
