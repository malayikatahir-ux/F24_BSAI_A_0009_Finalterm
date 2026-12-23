from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import IntegrityError, transaction
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView
from .forms import SignUpForm, TicketForm
from .models import Ticket


class SignUp(CreateView):
    form_class = SignUpForm
    template_name = "registration/login.html"
    extra_context = {"signup": True}
    success_url = reverse_lazy("ticket_list")

    def form_valid(self, form):
        # Two requests can both pass validation before either account is saved.
        username = form.cleaned_data["username"]
        try:
            with transaction.atomic():
                response = super().form_valid(form)
        except IntegrityError:
            if not get_user_model().objects.filter(username__iexact=username).exists():
                raise
            form.add_error("username", form.duplicate_message)
            return self.form_invalid(form)
        login(self.request, self.object)
        return response


class TicketList(LoginRequiredMixin, ListView):
    queryset = Ticket.objects.select_related("category", "reporter")
    ordering = ["-created_at", "-pk"]
    template_name = "ticket_list.html"

    def get_queryset(self):
        tickets = super().get_queryset()
        if self.request.GET.get("mine") == "1":
            return tickets.filter(reporter=self.request.user)
        return tickets

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["mine"] = self.request.GET.get("mine") == "1"
        return context


class TicketDetail(LoginRequiredMixin, DetailView):
    model = Ticket
    template_name = "ticket_detail.html"


class TicketCreate(LoginRequiredMixin, CreateView):
    form_class = TicketForm
    template_name = "ticket_form.html"

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        return super().form_valid(form)


class TicketUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "ticket_form.html"

    def test_func(self):
        return self.get_object().reporter == self.request.user
