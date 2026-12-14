from django.db import models
from django.contrib.auth import get_user_model


class Watch(models.Model):
    MOVEMENT_CHOICES = [
        ('automatic', 'Automatic'),
        ('manual', 'Manual'),
        ('quartz', 'Quartz'),
        ('solar', 'Solar')
    ]

    CONDITION_CHOICES = [
        ('mint', 'Mint'),
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair')
    ]

    owner = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='watches')
    brand = models.CharField(max_length=80)
    model = models.CharField(max_length=80)
    reference_number = models.CharField(max_length=50, blank=True)
    movement = models.CharField(max_length=20, choices=MOVEMENT_CHOICES)
    case_size_mm = models.PositiveIntegerField(null=True, blank=True)
    case_material = models.CharField(max_length=50, blank=True)
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    image_url = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.brand} {self.model}'

    class Meta:
        db_table = 'watches'
        ordering = ['-created_at']


class ServiceRecord(models.Model):
    watch = models.ForeignKey(Watch,on_delete=models.CASCADE,related_name='service_records')
    service_date = models.DateField()
    service_center = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.watch} - {self.service_date}'

    class Meta:
        db_table = 'service_records'
        ordering = ['-service_date']


class Listing(models.Model):
    LISTING_TYPE_CHOICES = [
        ('for-sale', 'For Sale'),
        ('service-wanted', 'Service Wanted')
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('closed', 'Closed')
    ]

    seller = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='listings')
    watch = models.ForeignKey(Watch,on_delete=models.CASCADE,related_name='listings')
    listing_type = models.CharField(max_length=20, choices=LISTING_TYPE_CHOICES)
    asking_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.watch} - {self.listing_type}'

    class Meta:
        db_table = 'listings'
        ordering = ['-created_at']
