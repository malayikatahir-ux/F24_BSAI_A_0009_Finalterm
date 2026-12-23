from django.urls import path
from .views import TicketList, TicketDetail

urlpatterns = [
    path("", TicketList.as_view(), name="ticket_list"),
    path("tickets/<int:pk>/", TicketDetail.as_view(), name="ticket_detail"),
]
