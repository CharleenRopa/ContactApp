

from django.shortcuts import render, get_object_or_404, redirect
from .forms import ContactForm
from .models import Contact

# Contact List (Homepage)
def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contact_handler/contact_list.html', {'contacts': contacts})

# Contact Detail
def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contact_handler/contact_detail.html', {'contact': contact})

# Add Contact
def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_handler:homepage')
    else:
        form = ContactForm()
    return render(request, 'contact_handler/contact_form.html', {'form': form})

# Edit Contact
def contact_edit(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_handler:homepage')
    else:
        form = ContactForm(instance=contact)
    return render(request, 'contact_handler/contact_form.html', {'form': form})

# Delete Contact
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('contact_handler:homepage')
    return render(request, 'contact_handler/confirm_delete.html', {'contact': contact})
