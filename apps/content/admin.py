
from django.contrib import admin
from .models import Testimonial, Achievement, WorkStep, FAQ, Package, Brand, SpecialAdvert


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