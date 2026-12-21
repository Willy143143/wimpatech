
from django.core.validators import MinValueValidator, MaxValueValidator
from urllib.parse import quote
from django.db import models

class Testimonial(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    photo = models.ImageField(
        upload_to='testimonials/',
        blank=True,
        null=True
    )
    rating = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text='Number of stars, from 1 to 5.'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

class Achievement(models.Model):
    title = models.CharField(max_length=100)
    number = models.PositiveIntegerField(default=0)
    suffix = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.title


class WorkStep(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(
        max_length=50,
        blank=True,
        help_text='Example: message-circle, palette, check-circle'
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.question

class Package(models.Model):
    name = models.CharField(max_length=100)
    price = models.CharField(
        max_length=60,
        help_text='Example: UGX 50,000 or From UGX 100,000'
    )
    description = models.CharField(max_length=160, blank=True)
    features = models.TextField(help_text='One feature per line.')
    is_popular = models.BooleanField(
        default=False,
        help_text='Highlights this package as the best choice.'
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

    @property
    def features_list(self):
        return [line.strip() for line in self.features.splitlines() if line.strip()]


class Brand(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='brands/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class SpecialAdvert(models.Model):
    badge = models.CharField(
        max_length=40,
        default='Special Offer',
        help_text='Small label on top, e.g. Special Offer, New, Limited Time.'
    )
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=220, blank=True)
    image = models.ImageField(
        upload_to='adverts/',
        blank=True,
        null=True,
        help_text='Optional. A wide image works best.'
    )
    button_text = models.CharField(max_length=40, default='Claim on WhatsApp')
    button_link = models.URLField(
        blank=True,
        help_text='Optional. Leave empty to open WhatsApp with this advert title.'
    )
    ends_on = models.DateField(
        blank=True,
        null=True,
        help_text='Optional. The advert hides itself after this date.'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def action_url(self):
        if self.button_link:
            return self.button_link
        text = f"Hi WiMPa, I'm interested in: {self.title}"
        return f'https://wa.me/256763613594?text={quote(text)}'

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email


class NewsletterCampaign(models.Model):
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    is_sent = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Newsletter Campaign"
        verbose_name_plural = "Newsletter Campaigns"

    def __str__(self):
        return self.subject


        
