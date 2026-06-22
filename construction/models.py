from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from PIL import Image


CATEGORY_CHOICES = [
    ('construction', 'Курулуш'),
    ('repair', 'Ремонт'),
    ('cleaning', 'Тазалоо'),
    ('electric', 'Электрик'),
    ('plumbing', 'Сантехник'),
]
class Service(models.Model):
    """Кызмат түрлөрү"""
    name = models.CharField(max_length=200, verbose_name="Кызмат аталышы")
    description = models.TextField(verbose_name="Сыпаттама")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Баасы")
    image = models.ImageField(upload_to='services/', verbose_name="Сүрөтү", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, blank=True, null=True, verbose_name="Категория")


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Кызмат"
        verbose_name_plural = "Кызматтар"


class Order(models.Model):
    """Заказдар"""
    STATUS_CHOICES = [
        ('new', 'Жаңы'),
        ('in_progress', 'Аткарылып жатат'),
        ('completed', 'Аткарылды'),
        ('cancelled', 'Жокко чыгарылды'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Колдонуучу")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name="Кызмат")
    address = models.CharField(max_length=300, verbose_name="Дареги")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    date = models.DateTimeField(verbose_name="Керектүү убакыт", default=timezone.now)
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.service.name}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказдар"
        ordering = ['-created_at']


# ==================== ПРОФИЛЬ МОДЕЛИ ====================

class Profile(models.Model):
    """Колдонуучунун профили"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Колдонуучу", related_name='profile')
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    address = models.CharField(max_length=300, blank=True, verbose_name="Дареги")
    avatar = models.ImageField(upload_to='avatars/', verbose_name="Аватар", blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True, verbose_name="Өзүм жөнүндө")
    birth_date = models.DateField(null=True, blank=True, verbose_name="Туулган күн")
    telegram = models.CharField(max_length=100, blank=True, verbose_name="Telegram")
    instagram = models.CharField(max_length=100, blank=True, verbose_name="Instagram")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Катталган убакыт")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Акыркы оңдоо")

    def __str__(self):
        return f"{self.user.username} - Профиль"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.avatar:
            # Сүрөттүн өлчөмүн кичирейтүү (300x300)
            try:
                img = Image.open(self.avatar.path)
                if img.height > 300 or img.width > 300:
                    output_size = (300, 300)
                    img.thumbnail(output_size)
                    img.save(self.avatar.path)
            except:
                pass  # Эгерде сүрөт файлы жок болсо

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профилдер"


# ==================== СИГНАЛДАР ====================
# Жаңы колдонуучу катталганда автоматтык түрдө профиль түзүү

from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Жаңы колдонуучу катталганда профиль түзүү"""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Колдонуучу сакталганда профилди сактоо"""
    if hasattr(instance, 'profile'):
        instance.profile.save()



