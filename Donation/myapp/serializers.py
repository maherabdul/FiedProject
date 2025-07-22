from rest_framework import serializers
from .models import PatDor, Donation

from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import PatDor

class PatDorSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatDor
        fields = [
            'patdor_id',
            'full_name',
            'email',
            'password',
            'phone_no',
            'role',
            'dnpref',
            'med_cond',
        ]
        extra_kwargs = {
            'password': {'write_only': True}  # 🔒 Hide password in responses
        }

    def create(self, validated_data):
        # 🔑 Hash password before saving
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

class PatDorLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
    role = serializers.ChoiceField(choices=[('donor','Donor'), ('patient','Patient')])


from rest_framework import serializers
from .models import Donation, PatDor

# serializers.py
from rest_framework import serializers
from .models import Donation

class DonationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = ['donation_id', 'donor', 'patient', 'don_type', 'amount', 'equipment_name']

    def validate(self, data):
        don_type = data.get('don_type')
        if don_type == 'Money':
            if data.get('amount') is None:
                raise serializers.ValidationError({"amount": "Amount is required for Money donations"})
            data['equipment_name'] = ""  # ensure blank
        elif don_type == 'Equipment':
            if not data.get('equipment_name'):
                raise serializers.ValidationError({"equipment_name": "Equipment name is required for Equipment donations"})
            data['amount'] = None  # ensure null
        else:
            raise serializers.ValidationError({"don_type": "Invalid donation type"})
        return data
