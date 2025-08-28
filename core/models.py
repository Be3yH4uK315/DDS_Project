from django.db import models
from django.utils import timezone

# --- Справочники ---

class Type(models.Model):
    """Тип операции: Пополнение или Списание."""
    name = models.CharField(max_length=100, unique=True, verbose_name="Название типа")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"

class Status(models.Model):
    """Статус операции: Бизнес, Личное, Налог и т.д."""
    name = models.CharField(max_length=100, unique=True, verbose_name="Название статуса")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"

class Category(models.Model):
    """Категория, привязанная к определенному типу операции."""
    name = models.CharField(max_length=100, verbose_name="Название категории")
    type = models.ForeignKey(Type, on_delete=models.CASCADE, related_name="categories", verbose_name="Тип")

    def __str__(self):
        return f"{self.name} ({self.type.name})"

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        unique_together = ('name', 'type')

class Subcategory(models.Model):
    """Подкатегория, привязанная к определенной категории."""
    name = models.CharField(max_length=100, verbose_name="Название подкатегории")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="subcategories", verbose_name="Категория")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"
        unique_together = ('name', 'category')


# --- Основная модель для записей ---

class Transaction(models.Model):
    """Модель для записи о движении денежных средств."""
    created_date = models.DateField(default=timezone.now, verbose_name="Дата создания")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сумма (руб.)")
    comment = models.TextField(blank=True, null=True, verbose_name="Комментарий")

    status = models.ForeignKey(Status, on_delete=models.PROTECT, verbose_name="Статус")
    type = models.ForeignKey(Type, on_delete=models.PROTECT, verbose_name="Тип")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name="Категория")
    subcategory = models.ForeignKey(Subcategory, on_delete=models.PROTECT, verbose_name="Подкатегория")

    def __str__(self):
        return f"Запись от {self.created_date.strftime('%d.%m.%Y')} на сумму {self.amount}"

    class Meta:
        verbose_name = "Запись ДДС"
        verbose_name_plural = "Записи ДДС"
        ordering = ['-created_date']