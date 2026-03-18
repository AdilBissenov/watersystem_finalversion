from django.contrib import admin, messages
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from .forms import ExcelImportForm
from .models import Canal
from .utils import import_canals_from_excel


@admin.action(description="Переместить выбранные записи в архив")
def archive_canals(modeladmin, request, queryset):
    updated_count = queryset.update(
        is_archived=True,
        archived_at=timezone.now()
    )
    modeladmin.message_user(
        request,
        f"В архив перемещено записей: {updated_count}",
        level=messages.SUCCESS,
    )


@admin.action(description="Восстановить выбранные записи из архива")
def unarchive_canals(modeladmin, request, queryset):
    updated_count = queryset.update(
        is_archived=False,
        archived_at=None
    )
    modeladmin.message_user(
        request,
        f"Восстановлено из архива записей: {updated_count}",
        level=messages.SUCCESS,
    )


@admin.register(Canal)
class CanalAdmin(admin.ModelAdmin):
    list_display = (
        "row_number",
        "canal_code",
        "canal_name",
        "branch",
        "canal_level",
        "district",
        "length_km",
        "final_reconstruction_priority_score",
        "is_archived",
        "archived_at",
    )

    search_fields = (
        "canal_code",
        "canal_name",
        "magistral_canal",
        "inter_farm_canal",
        "intra_farm_canal",
        "district",
    )

    list_filter = (
        "branch",
        "canal_level",
        "district",
        "is_archived",
    )

    actions = [archive_canals, unarchive_canals]

    change_list_template = "admin/canals/canal/change_list.html"

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        archived = request.GET.get("is_archived__exact")

        if archived in ("0", "1"):
            return qs
        return qs.filter(is_archived=False)

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "import-excel/",
                self.admin_site.admin_view(self.import_excel_view),
                name="canals_canal_import_excel",
            ),
        ]
        return custom_urls + urls

    def import_excel_view(self, request):
        if request.method == "POST":
            form = ExcelImportForm(request.POST, request.FILES)
            if form.is_valid():
                excel_file = form.cleaned_data["excel_file"]

                if not excel_file.name.endswith((".xlsx", ".xls")):
                    self.message_user(
                        request,
                        "Нужно загрузить Excel файл формата .xlsx или .xls",
                        level=messages.ERROR,
                    )
                    return HttpResponseRedirect(request.path)

                try:
                    result = import_canals_from_excel(excel_file)
                    self.message_user(
                        request,
                        f"Импорт завершён. Филиал: {result['branch']}. "
                        f"Создано: {result['created']}, "
                        f"обновлено: {result['updated']}, "
                        f"пропущено: {result['skipped']}.",
                        level=messages.SUCCESS,
                    )
                    return HttpResponseRedirect(reverse("admin:canals_canal_changelist"))
                except Exception as e:
                    self.message_user(
                        request,
                        f"Ошибка импорта: {e}",
                        level=messages.ERROR,
                    )
                    return HttpResponseRedirect(request.path)
        else:
            form = ExcelImportForm()

        context = {
            **self.admin_site.each_context(request),
            "opts": self.model._meta,
            "form": form,
            "title": "Импорт каналов из Excel",
        }
        return render(request, "admin/canals/canal/import_excel.html", context)