from django.db import models


class Canal(models.Model):
    CANAL_LEVELS = [
        ('MK', 'Магистральный канал'),
        ('MHK', 'Межхозяйственный канал'),
        ('VHK', 'Внутрихозяйственный канал'),
    ]

    # Иерархия и идентификация
    row_number = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name='№ п/н'
    )

    branch = models.TextField(
        max_length=100,
        default='BAK',
        verbose_name='Филиал'
    )

    magistral_canal = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Магистральный канал'
    )

    inter_farm_canal = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Межхозяйственный канал'
    )

    intra_farm_canal = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Внутрихозяйственный канал'
    )

    canal_code = models.TextField(
        max_length=100,
        unique=True,
        verbose_name='Код канала'
    )

    canal_name = models.TextField(
        max_length=255,
        verbose_name='Название канала'
    )

    canal_level = models.TextField(
        max_length=10,
        choices=CANAL_LEVELS,
        default='MK',
        verbose_name='Уровень канала'
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Родительский канал'
    )

    district = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Район'
    )

    # Площади и использование
    project_area_ha = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Проектная площадь, га'
    )

    actual_area_ha = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Фактическая площадь, га'
    )

    usage_coefficient_percent = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Коэффициент использования, %'
    )

    project_area_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по проектной площади'
    )

    current_water_users = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Текущее количество водопользователей'
    )

    potential_water_users = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Потенциальное количество водопользователей'
    )

    hydro_posts_count = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Количество гидропостов'
    )

    length_km = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Протяженность, км'
    )

    hydro_post_density = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Нагрузка на гидропосты'
    )

    hydro_post_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по гидропостам'
    )

    water_use_density = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Нагрузка водопользователей'
    )

    water_users_load_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по водопользователям'
    )

    area_per_km = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Площадь на 1 км'
    )

    area_load_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по нагрузке площади'
    )

    sez_reconstruction_priority = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Приоритет реконструкции СЭЗ'
    )

    # Техническое состояние
    construction_type = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Тип конструкции'
    )

    construction_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по типу конструкции'
    )

    destruction_degree = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Степень разрушений'
    )

    destruction_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по разрушениям'
    )

    canal_condition = models.TextField(
        null=True,
        blank=True,
        verbose_name='Состояние канала'
    )

    canal_condition_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по состоянию канала'
    )

    canal_depth_m = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Глубина канала, м'
    )

    pumping_stations = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Насосные станции'
    )

    pumping_dependency_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по насосным станциям'
    )

    design_capacity_m3s = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        null=True,
        blank=True,
        verbose_name='Проектная пропускная способность, м3/с'
    )

    actual_capacity_m3s = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        null=True,
        blank=True,
        verbose_name='Фактическая пропускная способность, м3/с'
    )

    hydraulic_efficiency_percent = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Гидравлическая эффективность, %'
    )

    hydraulic_efficiency_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по гидравлической эффективности'
    )

    technical_priority_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итог техсостояния'
    )

    # Водоснабжение
    water_source = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Источник водоснабжения'
    )

    delivery_technology = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Технология подачи воды'
    )

    water_source_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по источнику водоснабжения'
    )

    available_water_supply_m3s = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        null=True,
        blank=True,
        verbose_name='Обеспеченный объем воды, м3/с'
    )

    available_water_supply_percent = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Обеспеченность водой, %'
    )

    water_supply_volume_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по водообеспеченности'
    )

    reservoirs_on_supply_line = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Наличие водоемов по тракту водоподачи'
    )

    reservoirs_on_supply_line_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по водоемам на тракте'
    )

    reservoirs_along_canal = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Наличие водоемов вдоль канала'
    )

    reservoirs_along_canal_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по водоемам вдоль канала'
    )

    water_source_priority_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итог по водоисточнику'
    )

    # Документы и цифровизация
    title_documents = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Правоустанавливающие документы'
    )

    design_estimate_docs = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='ПСД'
    )

    canal_passport = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Паспорт канала'
    )

    modern_irrigation_tech = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Современные технологии орошения'
    )

    modern_irrigation_tech_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по современным технологиям'
    )

    feasibility_budget_requests = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Наличие ТЭО / бюджетных заявок'
    )

    feasibility_budget_requests_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по ТЭО / заявкам'
    )

    telemetry_scada = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Телеметрия / SCADA'
    )

    telemetry_scada_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по телеметрии'
    )

    digitalization_priority_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итог по цифровизации'
    )

    # Эксплуатация и ремонт
    last_major_repair_date = models.TextField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Дата последнего капремонта'
    )

    repair_inspection_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по сроку ремонта'
    )

    repaired_sections = models.TextField(
        null=True,
        blank=True,
        verbose_name='Участки, охваченные ремонтом'
    )

    repair_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по объему ремонта'
    )

    actual_usage_recent_seasons = models.TextField(
        null=True,
        blank=True,
        verbose_name='Фактическое использование за последние 3 года'
    )

    actual_usage_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Баллы по фактическому использованию'
    )

    operation_priority_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итог по эксплуатации'
    )

    # Итог
    final_reconstruction_priority_score = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итоговый приоритет реконструкции'
    )

    # Геоданные
    geojson = models.JSONField(
        null=True,
        blank=True,
        verbose_name='GeoJSON'
    )

    # Архив
    is_archived = models.BooleanField(
        default=False,
        verbose_name='В архиве'
    )

    archived_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Дата архивации'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Создано'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Обновлено'
    )

    class Meta:
        verbose_name = 'Канал'
        verbose_name_plural = 'Каналы'
        ordering = ['row_number', 'canal_code']

    def __str__(self):
        return f'{self.canal_code} - {self.canal_name}'