from django.views.generic import DetailView, ListView
from .models import Ticket


class TicketList(ListView):
    queryset = Ticket.objects.select_related("category", "reporter")
    ordering = ["-created_at", "-pk"]
    template_name = "ticket_list.html"


class TicketDetail(DetailView):
    model = Ticket
    template_name = "ticket_detail.html"
