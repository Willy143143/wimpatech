
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EnquiryForm


def contact(request):

    if request.method == 'POST':

        form = EnquiryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Thank you! Your enquiry has been submitted successfully.'
            )

            return redirect('home')

    else:
        form = EnquiryForm()

    return render(request, 'contact/contact.html', {
        'form': form,
    })
