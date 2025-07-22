from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from .models import PatDor, Donation
from django.contrib.auth.hashers import make_password, check_password

from .serializers import PatDorSerializer, DonationSerializer

# ----------------- PatDor CRUD -----------------
class PatDorAPI(APIView):

    def get(self, request, patdor_id=None):
        if patdor_id:
            # Get single PatDor
            try:
                patdor = PatDor.objects.get(pk=patdor_id)
            except PatDor.DoesNotExist:
                return Response({"error": "PatDor not found"}, status=status.HTTP_404_NOT_FOUND)
            serializer = PatDorSerializer(patdor)
            return Response(serializer.data)
        else:
            # List all PatDor
            patdors = PatDor.objects.all()
            serializer = PatDorSerializer(patdors, many=True)
            return Response(serializer.data)

    def post(self, request):
        # Create new PatDor
        serializer = PatDorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, patdor_id):
        # Update PatDor
        try:
            patdor = PatDor.objects.get(pk=patdor_id)
        except PatDor.DoesNotExist:
            return Response({"error": "PatDor not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = PatDorSerializer(patdor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, patdor_id):
        # Delete PatDor
        try:
            patdor = PatDor.objects.get(pk=patdor_id)
        except PatDor.DoesNotExist:
            return Response({"error": "PatDor not found"}, status=status.HTTP_404_NOT_FOUND)
        patdor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------- Donation CRUD -----------------
class DonationAPI(APIView):
    """
    Donation API
    - GET /api/donation/                → list all donations
    - GET /api/donation/<id>/           → get single donation
    - POST /api/donation/               → create donation
    - PUT /api/donation/<id>/           → update donation (replace)
    - PATCH /api/donation/<id>/         → partial update
    - DELETE /api/donation/<id>/        → delete donation
    """

    def get(self, request, donation_id=None):
        if donation_id:
            # Get single Donation
            try:
                donation = Donation.objects.get(pk=donation_id)
            except Donation.DoesNotExist:
                return Response(
                    {"error": "Donation not found"},
                    status=status.HTTP_404_NOT_FOUND
                )
            serializer = DonationSerializer(donation)
            return Response(serializer.data)

        # List all Donations
        donations = Donation.objects.all().order_by("-date")
        serializer = DonationSerializer(donations, many=True)
        return Response(serializer.data)

    def post(self, request):
        # Create new Donation
        serializer = DonationSerializer(data=request.data)
        if serializer.is_valid():
            donation = serializer.save()
            return Response(
                DonationSerializer(donation).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, donation_id):
        # Full update Donation
        try:
            donation = Donation.objects.get(pk=donation_id)
        except Donation.DoesNotExist:
            return Response(
                {"error": "Donation not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = DonationSerializer(donation, data=request.data)
        if serializer.is_valid():
            donation = serializer.save()
            return Response(DonationSerializer(donation).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, donation_id):
        # Partial update Donation
        try:
            donation = Donation.objects.get(pk=donation_id)
        except Donation.DoesNotExist:
            return Response(
                {"error": "Donation not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = DonationSerializer(donation, data=request.data, partial=True)
        if serializer.is_valid():
            donation = serializer.save()
            return Response(DonationSerializer(donation).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, donation_id):
        # Delete Donation
        try:
            donation = Donation.objects.get(pk=donation_id)
        except Donation.DoesNotExist:
            return Response(
                {"error": "Donation not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        donation.delete()
        return Response(
            {"message": "Donation deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )


from .serializers import PatDorLoginSerializer

class PatDorLoginAPI(APIView):
    """
    POST request with JSON: { email, password }
    Automatically checks role and logs in user
    """
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response(
                {"error": "Email and password are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Try to find the user by email
            user = PatDor.objects.get(email=email)
        except PatDor.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        # Check password
        if not check_password(password, user.password):
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        # Return user info without password
        data = {
            "patdor_id": user.patdor_id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role
        }

        return Response({"message": "Login successful", "user": data}, status=status.HTTP_200_OK)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    serializer = PatDorSerializer(request.user)
    return Response(serializer.data)