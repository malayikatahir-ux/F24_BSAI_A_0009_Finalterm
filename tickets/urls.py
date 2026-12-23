from django.urls import path
from .views import TicketList, TicketDetail, TicketCreate, TicketUpdate

urlpatterns = [
    path("", TicketList.as_view(), name="ticket_list"),
    path("tickets/new/", TicketCreate.as_view(), name="ticket_create"),
    path("tickets/<int:pk>/", TicketDetail.as_view(), name="ticket_detail"),
    path("tickets/<int:pk>/edit/", TicketUpdate.as_view(), name="ticket_edit"),
]
