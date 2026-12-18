from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ContactForm
from .models import Contact

class OwnerQuerysetMixin(LoginRequiredMixin):
    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)

class ContactListView(OwnerQuerysetMixin, ListView):
    model = Contact
    template_name = "contacts/contact_list.html"
    context_object_name = "contacts"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        query = self.request.GET.get("q", "").strip()
        if query:
            qs = qs.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(phone__icontains=query))
        return qs

class ContactDetailView(OwnerQuerysetMixin, DetailView):
    model = Contact
    template_name = "contacts/contact_detail.html"

class ContactCreateView(LoginRequiredMixin, CreateView):
    model = Contact
    form_class = ContactForm
    template_name = "contacts/contact_form.html"
    success_url = reverse_lazy("contact-list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ContactUpdateView(OwnerQuerysetMixin, UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = "contacts/contact_form.html"
    success_url = reverse_lazy("contact-list")

class ContactDeleteView(OwnerQuerysetMixin, DeleteView):
    model = Contact
    template_name = "contacts/contact_confirm_delete.html"
    success_url = reverse_lazy("contact-list")
