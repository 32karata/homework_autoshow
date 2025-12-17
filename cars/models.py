from django.db import models

class Car(models.Model):
    
    BODY_TYPE_CHOICES = [
        ('sedan', 'Седан'),
        ('hatchback', 'Хэтчбек'),
        ('suv', 'Внедорожник'),
        ('coupe', 'Купе'),
        ('wagon', 'Универсал'),
        ('minivan', 'Минивэн'),
        ('pickup', 'Пикап'),
    ]
    
    DRIVE_UNIT_CHOICES = [
        ('front', 'Передний'),
        ('rear', 'Задний'),
        ('all', 'Полный'),
    ]
    
    GEARBOX_CHOICES = [
        ('manual', 'Механическая'),
        ('automatic', 'Автоматическая'),
        ('robot', 'Роботизированная'),
        ('variator', 'Вариатор'),
    ]
    
    FUEL_TYPE_CHOICES = [
        ('petrol', 'Бензин'),
        ('diesel', 'Дизель'),
        ('electric', 'Электрический'),
        ('hybrid', 'Гибрид'),
    ]
    
    id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=100, verbose_name='Модель')
    year = models.PositiveIntegerField(verbose_name='Год выпуска')
    color = models.CharField(max_length=50, verbose_name='Цвет')
    mileage = models.PositiveIntegerField(verbose_name='Пробег')
    volume = models.FloatField(verbose_name='Объём двигателя')
    body_type = models.CharField(max_length=20, choices=BODY_TYPE_CHOICES, verbose_name='Тип кузова')
    drive_unit = models.CharField(max_length=20, choices=DRIVE_UNIT_CHOICES, verbose_name='Привод')
    gearbox = models.CharField(max_length=20, choices=GEARBOX_CHOICES, verbose_name='Коробка передач')
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES, verbose_name='Тип топлива')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    image = models.ImageField(upload_to='cars/', verbose_name='Изображение')
    
    def __str__(self):
        return f"{self.model} ({self.year})"
    
    class Meta:
        verbose_name = 'Автомобиль'
        verbose_name_plural = 'Автомобили'


class Sale(models.Model):
    id = models.AutoField(primary_key=True)
    client = models.ForeignKey('Client', on_delete=models.CASCADE, verbose_name='Клиент')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name='Автомобиль')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата продажи')
    
    def __str__(self):
        return f"Продажа {self.car.model} клиенту {self.client.full_name}"
    
    class Meta:
        verbose_name = 'Продажа'
        verbose_name_plural = 'Продажи'


class Client(models.Model):
    full_name = models.CharField(max_length=255, verbose_name='ФИО')
    birth_year = models.PositiveIntegerField(verbose_name='Год рождения')
    phone_number = models.CharField(
        max_length=20, 
        verbose_name='Номер телефона',
        blank=True,
        null=True,
        default=''
    )
    
    def __str__(self):
        return self.full_name
    
    class Meta:
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'