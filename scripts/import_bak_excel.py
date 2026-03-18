import os
import sys
from pathlib import Path
from decimal import Decimal, InvalidOperation

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from canals.models import Canal


def clean_str(value):
    if pd.isna(value):
        return ""
    return str(value).strip()


def clean_num(value):
    if pd.isna(value):
        return None

    if isinstance(value, (int, float)):
        return value

    value = str(value).strip()

    if not value or value.lower() == "nan":
        return None

    
    value = value.replace(" ", "").replace(",", ".")

    try:
        return Decimal(value)
    except (InvalidOperation, ValueError):
        return None



file_path = BASE_DIR / "Бак.xlsx"


df = pd.read_excel(file_path, header=2)


df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace("\n", " ", regex=False)
df.columns = df.columns.str.replace("  ", " ", regex=False)

print("Колонки из Excel:")
print(df.columns.tolist())
print()

created_count = 0
updated_count = 0
skipped_count = 0

for index, row in df.iterrows():
    magistral = clean_str(row.get("Магистральный канал"))
    inter = clean_str(row.get("Межхозяйственный канал"))
    intra = clean_str(row.get("Внутрихозяйственный канал"))
    district = clean_str(row.get("Район"))

   
    if intra:
        name = intra
        level = "VHK"
    elif inter:
        name = inter
        level = "MHK"
    elif magistral:
        name = magistral
        level = "MK"
    else:
        skipped_count += 1
        continue

    row_number = clean_num(row.get("№ п/н"))

    if row_number is not None:
        try:
            canal_code = f"BAK-{level}-{int(row_number):04d}"
        except Exception:
            canal_code = f"BAK-{level}-{index + 1:04d}"
    else:
        canal_code = f"BAK-{level}-{index + 1:04d}"

    obj, created = Canal.objects.update_or_create(
        canal_code=canal_code,
        defaults={
           
            "row_number": int(row_number) if row_number is not None else index + 1,
            "branch": "BAK",
            "magistral_canal": magistral,
            "inter_farm_canal": inter,
            "intra_farm_canal": intra,
            "canal_name": name,
            "canal_level": level,
            "district": district,

            # Площади и использование
            "project_area_ha": clean_num(row.get("Орошаемая площадь (проектная), га")),
            "actual_area_ha": clean_num(row.get("Орошаемая площадь (фактическая), га")),
            "usage_coefficient_percent": clean_num(row.get("Коэффициент использования проектной площади, %")),
            "project_area_score": clean_num(row.get("Оценка использования проектной (подвешенной) площади")),
            "current_water_users": clean_num(row.get("Текущее количество водопользователей, чел")),
            "potential_water_users": clean_num(row.get("Потенциальное количество водопользователей, чел")),
            "hydro_posts_count": clean_num(row.get("Количество гидропостов, ед.")),
            "length_km": clean_num(row.get("Протяженность канала, км")),
            "hydro_post_density": clean_num(row.get("Плотность гидропостов, ед./10 км")),
            "hydro_post_score": clean_num(row.get("Оценка использования гидропостов")),
            "water_use_density": clean_num(row.get("Плотность водопользования, чел/км")),
            "water_users_load_score": clean_num(row.get("Оценка загруженности по водопользователям")),
            "area_per_km": clean_num(row.get("Орошаемая площадь на 1 км канала, га/км")),
            "area_load_score": clean_num(row.get("Оценка загруженности по площади")),
            "sez_reconstruction_priority": clean_num(row.get("Приоритет реконструкции по СЭЗ, средний балл")),

           
            "construction_type": clean_str(row.get("Тип конструкции канала")),
            "construction_score": clean_num(row.get("Оценка конструкции канала")),
            "destruction_degree": clean_str(row.get("Сепень разрушений канала")),
            "destruction_score": clean_num(row.get("Оценка степени разрушений канала")),
            "canal_condition": clean_str(row.get("Состояние канала, фильтрация, дефекты, оборудование")),
            "canal_condition_score": clean_num(row.get("Оценка состояния канала, фильтрация, дефекты, оборудование")),
            "canal_depth_m": clean_num(row.get("Глубина канала, м")),
            "pumping_stations": clean_str(row.get("Наличие насосных станций")),
            "pumping_dependency_score": clean_num(row.get("Оценка зависимости от насосных станций")),
            "design_capacity_m3s": clean_num(row.get("Проектная пропускная способность, м³/с")),
            "actual_capacity_m3s": clean_num(row.get("Фактическая пропускная способность, м³/с")),
            "hydraulic_efficiency_percent": clean_num(row.get("Гидравлическая эффективность по пропускной способности канала, %")),
            "hydraulic_efficiency_score": clean_num(row.get("Оценка эффективности пропускной способности")),
            "technical_priority_score": clean_num(row.get("Приоритет реконструкции по техническому состоянию (средний балл)")),

            
            "water_source": clean_str(row.get("Источник водоснабжения (реки, водохранилища)")),
            "delivery_technology": clean_str(row.get("Технологии подачи")),
            "water_source_score": clean_num(row.get("Оценка источника водоснабжения")),
            "available_water_supply_m3s": clean_num(row.get("Объем доступной подачи воды (м³/с)")),
            "available_water_supply_percent": clean_num(row.get("Объем доступной подачи в % от проектной мощности")),
            "water_supply_volume_score": clean_num(row.get("Оценка объема подачи")),
            "reservoirs_on_supply_line": clean_str(row.get("Наличие водоёмов по линии подачи")),
            "reservoirs_on_supply_line_score": clean_num(row.get("Оценка наличия водоема по линии подачи")),
            "reservoirs_along_canal": clean_str(row.get("Наличие водоёмов вдоль канала")),
            "reservoirs_along_canal_score": clean_num(row.get("Оценка наличия водоема вдоль канала")),
            "water_source_priority_score": clean_num(row.get("Приоритет реконструкции по водоснабжению/водоисточникам (средний балл)")),

            
            "title_documents": clean_str(row.get("Наличие правоустанавливающих документов")),
            "design_estimate_docs": clean_str(row.get("Наличие проектно-сметной документации (ПСД)")),
            "canal_passport": clean_str(row.get("Наличие паспорта канала")),
            "modern_irrigation_tech": clean_str(row.get("Наличие современных технологий полива")),
            "modern_irrigation_tech_score": clean_num(row.get("Оценка наличия современных технологии полива")),
            "feasibility_budget_requests": clean_str(row.get("Наличие заявок на ТЭО / ГЧП / Бюджет")),
            "feasibility_budget_requests_score": clean_num(row.get("Оценка наличия заявок на ТЭО / ГЧП / Бюджет")),
            "telemetry_scada": clean_str(row.get("Наличие телеметрии / датчиков / SCADA")),
            "telemetry_scada_score": clean_num(row.get("Оценка наличия телеметрии / датчиков / SCADA")),
            "digitalization_priority_score": clean_num(row.get("Приоритет реконструкции документы/цифровизация")),

       
            "last_major_repair_date": clean_str(row.get("Дата последнего капитального ремонта или обследования")),
            "repair_inspection_score": clean_num(row.get("Оценка ремонта/обследования")),
            "repaired_sections": clean_str(row.get("Участки, охваченные ремонтом")),
            "repair_score": clean_num(row.get("Оценка ремонта")),
            "actual_usage_recent_seasons": clean_str(row.get("Фактическое использование (последние сезоны)")),
            "actual_usage_score": clean_num(row.get("Оценка использования")),
            "operation_priority_score": clean_num(row.get("Приоритет реконструкции по эксплуатации (средний балл)")),

            
            "final_reconstruction_priority_score": clean_num(row.get("Итоговый приоритет реконструкции (баллы)")),
        }
    )

    if created:
        created_count += 1
    else:
        updated_count += 1

print(f"Импорт завершен. Создано: {created_count}, Обновлено: {updated_count}, Пропущено: {skipped_count}")