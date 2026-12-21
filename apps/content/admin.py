
from django.contrib import admin, messages
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone

from django.core import signing
from django.urls import reverse

from .models import (
    Testimonial,
    Achievement,
    WorkStep,
    FAQ,
    Package,
    Brand,
    SpecialAdvert,
    NewsletterSubscriber,
    NewsletterCampaign,
)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'rating', 'is_active', 'created_at')
    list_filter = ('is_active', 'rating')
    search_fields = ('name', 'role', 'message')
    list_editable = ('is_active',)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'number', 'suffix', 'display_order', 'is_active')
    list_editable = ('number', 'display_order', 'is_active')
    list_filter = ('is_active',)


@admin.register(WorkStep)
class WorkStepAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active',)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_popular', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active', 'is_popular')


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')


@admin.register(SpecialAdvert)
class SpecialAdvertAdmin(admin.ModelAdmin):
    list_display = ('title', 'badge', 'ends_on', 'is_active', 'created_at')
    list_editable = ('is_active',)


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_at', 'is_active')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)
    list_editable = ('is_active',)



@admin.register(NewsletterCampaign)
class NewsletterCampaignAdmin(admin.ModelAdmin):
    list_display = ('subject', 'created_at', 'sent_at', 'is_sent')
    list_filter = ('is_sent', 'created_at')
    search_fields = ('subject', 'message')
    readonly_fields = ('created_at', 'sent_at')

    actions = ['send_newsletter']

    @admin.action(description="Send selected newsletter to subscribers")
    def send_newsletter(self, request, queryset):

        subscribers = list(
            NewsletterSubscriber.objects.filter(
                is_active=True
            ).values_list('id', 'email')
        )

        if not subscribers:
            self.message_user(
                request,
                "There are no active subscribers.",
                level=messages.WARNING
            )
            return

        for campaign in queryset:

            if campaign.is_sent:
                self.message_user(
                    request,
                    f'"{campaign.subject}" has already been sent.',
                    level=messages.WARNING
                )
                continue

            try:
                for subscriber_id, email in subscribers:

                    token = signing.dumps(
                        subscriber_id,
                        salt='wimpa-newsletter-unsubscribe'
                    )

                    unsubscribe_url = request.build_absolute_uri(
                        reverse(
                            'unsubscribe_newsletter',
                            kwargs={'token': token}
                        )
                    )

                    html_message = render_to_string(
                        'emails/newsletter.html',
                        {
                            'subject': campaign.subject,
                            'message': campaign.message,
                            'unsubscribe_url': unsubscribe_url,
                        }
                    )

                    email_message = EmailMultiAlternatives(
                        subject=campaign.subject,
                        body=campaign.message,
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        to=[email],
                    )

                    email_message.attach_alternative(
                        html_message,
                        "text/html"
                    )

                    email_message.send(fail_silently=False)

                campaign.is_sent = True
                campaign.sent_at = timezone.now()
                campaign.save(
                    update_fields=['is_sent', 'sent_at']
                )

                self.message_user(
                    request,
                    f'"{campaign.subject}" was sent successfully.',
                    level=messages.SUCCESS
                )

            except Exception as error:
                self.message_user(
                    request,
                    f'Sending "{campaign.subject}" failed: {error}',
                    level=messages.ERROR
                )
