from django.contrib import admin

from AppointmentApp.models import Appointment, Status

# Register your models here.
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    fields = ('appointement_date', 'doctor')
    ordering = ('appointement_date',)


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmer_rendez_vous(modeladmin, request, queryset):
    nb = queryset.update(Status=Status.CONFIRMED)
    modeladmin.message_user(request, f"{nb} rendez-vous confirmé(s).")


@admin.action(description="Annuler les rendez-vous sélectionnés")
def annuler_rendez_vous(modeladmin, request, queryset):
    nb = queryset.update(Status=Status.CANCELLED)
    modeladmin.message_user(request, f"{nb} rendez-vous annulé(s).")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointement_date', 'doctor', 'patient', 'Status', 'duration_minute')
    search_fields = ('reason', 'doctor__username', 'patient__username')
    list_filter = ('Status', 'appointement_date', 'doctor')

    # createdAt (auto_now_add) et updatedAt (auto_now) ne sont pas éditables :
    # ils doivent être en lecture seule pour apparaître dans les fieldsets.
    readonly_fields = ('createdAt', 'updatedAt')

    fieldsets = (
        ('Rendez-vous', {
            'fields': ('appointement_date', 'duration_minute', 'reason', 'Status'),
        }),
        ('Participants', {
            'fields': ('doctor', 'patient'),
        }),
        ('Dates système', {
            'fields': ('createdAt', 'updatedAt'),
        }),
    )

    actions = [confirmer_rendez_vous, annuler_rendez_vous]
