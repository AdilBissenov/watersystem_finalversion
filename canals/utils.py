from decimal import Decimal, InvalidOperation

import pandas as pd

from .models import Canal


COLUMNS = [
    "№ п/н",
    "Магистральный канал",
    "Межхозяйственный канал",
    "Внутрихозяйственный канал",
    "Район",
    "Орошаемая площадь (проектная), га",
    "Орошаемая площадь (фактическая), га",
    "Коэффициент использования проектной площади, %",
    "Оценка использования проектной (подвешенной) площади",
    "Текущее количество водопользователей, чел",
    "Потенциальное количество водопользователей, чел",
    "Количество гидропостов, ед.",
    "Протяженность канала, км",
    "Плотность гидропостов, ед./10 км",
    "Оценка использования гидропостов",
    "Плотность водопользования, чел/км",
    "Оценка загруженности по водопользователям",
    "Орошаемая площадь на 1 км канала, га/км",
    "Оценка загруженности по площади",
    "Приоритет реконструкции по СЭЗ, средний балл",
    "Тип конструкции канала",
    "Оценка конструкции канала",
    "Сепень разрушений канала",
    "Оценка степени разрушений канала",
    "Состояние канала, фильтрация, дефекты, оборудование",
    "Оценка состояния канала, фильтрация, дефекты, оборудование",
    "Глубина канала, м",
    "Наличие насосных станций",
    "Оценка зависимости от насосных станций",
    "Проектная пропускная способность, м³/с",
    "Фактическая пропускная способность, м³/с",
    "Гидравлическая эффективность по пропускной способности канала, %",
    "Оценка эффективности пропускной способности",
    "Приоритет реконструкции по техническому состоянию (средний балл)",
    "Источник водоснабжения (реки, водохранилища)",
    "Технологии подачи",
    "Оценка источника водоснабжения",
    "Объем доступной подачи воды (м³/с)",
    "Объем доступной подачи в % от проектной мощности",
    "Оценка объема подачи",
    "Наличие водоёмов по линии подачи",
    "Оценка наличия водоема по линии подачи",
    "Наличие водоёмов вдоль канала",
    "Оценка наличия водоема вдоль канала",
    "Приоритет реконструкции по водоснабжению/водоисточникам (средний балл)",
    "Наличие правоустанавливающих документов",
    "Наличие проектно-сметной документации (ПСД)",
    "Наличие паспорта канала",
    "Наличие современных технологий полива",
    "Оценка наличия современных технологии полива",
    "Наличие заявок на ТЭО / ГЧП / Бюджет",
    "Оценка наличия заявок на ТЭО / ГЧП / Бюджет",
    "Наличие телеметрии / датчиков / SCADA",
    "Оценка наличия телеметрии / датчиков / SCADA",
    "Приоритет реконструкции документы/цифровизация",
    "Дата последнего капитального ремонта или обследования",
    "Оценка ремонта/обследования",
    "Участки, охваченные ремонтом",
    "Оценка ремонта",
    "Фактическое использование (последние сезоны)",
    "Оценка использования",
    "Приоритет реконструкции по эксплуатации (средний балл)",
    "Итоговый приоритет реконструкции (баллы)",
]


def detect_branch_from_filename(filename: str) -> str:
    name = (filename or "").lower()

    mapping = [
        (["бак", "bak"], "BAK"),
        (["вкф", "вко", "восточно", "шығыс"], "VKO"),
        (["зко", "западно"], "ZKO"),
        (["акмол"], "AKM"),
        (["абай"], "ABA"),
        (["жетісу", "жетису"], "ZHT"),
        (["кызылорд", "қызылорд"], "KYZ"),
        (["жамбыл"], "ZMB"),
        (["шымкент"], "SHY"),
        (["туркестан"], "TRK"),
        (["атырау"], "ATY"),
        (["мангистау", "маңғыстау"], "MNG"),
        (["актоб", "ақтөбе"], "AKT"),
        (["павлодар"], "PAV"),
        (["костанай", "қостанай"], "KST"),
        (["караганд", "қарағанды"], "KAR"),
        (["алмат"], "ALM"),
        (["северо", "солтүстік"], "SEV"),
    ]

    for keywords, code in mapping:
        if any(word in name for word in keywords):
            return code

    return "UNK"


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


def is_data_row(first_cell):
    if pd.isna(first_cell):
        return False
    return str(first_cell).strip().isdigit()


def import_canals_from_excel(file_obj, branch_name=None):
    if branch_name is None:
        branch_name = detect_branch_from_filename(getattr(file_obj, "name", ""))

    raw_df = pd.read_excel(file_obj, header=None)

    start_idx = None
    for i in range(len(raw_df)):
        if is_data_row(raw_df.iloc[i, 0]):
            start_idx = i
            break

    if start_idx is None:
        raise ValueError("Не удалось найти строки с данными в Excel файле.")

    df = raw_df.iloc[start_idx:, :].copy()

    actual_cols = df.shape[1]
    expected_cols = len(COLUMNS)

    if actual_cols < expected_cols:
        for i in range(actual_cols, expected_cols):
            df[i] = None
    elif actual_cols > expected_cols:
        df = df.iloc[:, :expected_cols]

    df.columns = COLUMNS
    df = df.dropna(how="all")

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
                canal_code = f"{branch_name}-{level}-{int(row_number):04d}"
            except Exception:
                canal_code = f"{branch_name}-{level}-{index + 1:04d}"
        else:
            canal_code = f"{branch_name}-{level}-{index + 1:04d}"

        _, created = Canal.objects.update_or_create(
            canal_code=canal_code,
            defaults={
                "row_number": int(row_number) if row_number is not None else index + 1,
                "branch": branch_name,
                "magistral_canal": magistral,
                "inter_farm_canal": inter,
                "intra_farm_canal": intra,
                "canal_name": name,
                "canal_level": level,
                "district": district,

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
            },
        )

        if created:
            created_count += 1
        else:
            updated_count += 1

    return {
        "branch": branch_name,
        "created": created_count,
        "updated": updated_count,
        "skipped": skipped_count,
    }