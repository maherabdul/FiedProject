from django.db import models

# Role choices
ROLE_CHOICES = [
    ('donor', 'Donor'),
    ('patient', 'Patient'),
]

class PatDor(models.Model):
    """Unified table for both donors and patients"""
    patdor_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    phone_no = models.CharField(max_length=20)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    dnpref = models.CharField(max_length=100, blank=True, null=True)   # only for donors
    med_cond = models.TextField(blank=True, null=True)                  # only for patients

    def __str__(self):
        return f"{self.full_name} ({self.role})"

class Donation(models.Model):
    """Donation linking a donor to a patient"""
    donation_id = models.AutoField(primary_key=True)
    
    donor = models.ForeignKey(
        PatDor, on_delete=models.CASCADE, related_name='donations_made',
        limit_choices_to={'role': 'donor'}
    )
    patient = models.ForeignKey(
        PatDor, on_delete=models.CASCADE, related_name='donations_received',
        limit_choices_to={'role': 'patient'}
    )

    DONATION_TYPES = [
        ("Money", "Money"),
        ("Equipment", "Equipment"),
    ]
    don_type = models.CharField(max_length=20, choices=DONATION_TYPES)

    # These fields depend on donation type
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  
    equipment_name = models.CharField(max_length=255, null=True, blank=True)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.don_type == "Money":
            return f"Money {self.amount} from {self.donor.full_name} to {self.patient.full_name}"
        else:
            return f"Equipment ({self.equipment_name}) from {self.donor.full_name} to {self.patient.full_name}"
