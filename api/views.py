from rest_framework.response import Response
from rest_framework.views import APIView


class HealthView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({'status': 'ok'})


class CalculateEstimateView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        # Minimal calculator endpoint (demo-only, no persistence).
        vehicle_type = request.data.get('vehicle_type', 'petrol')
        weekly_distance_km = float(request.data.get('weekly_distance_km', 0) or 0)
        monthly_electricity_kwh = float(request.data.get('monthly_electricity_kwh', 0) or 0)

        vehicle_factor_kg_per_km = {
            'petrol': 0.20,
            'diesel': 0.24,
            'electric': 0.05,
        }.get(vehicle_type, 0.20)

        electricity_factor_kg_per_kwh = 0.233  # demo-only

        weekly_vehicle_emissions_kg = weekly_distance_km * vehicle_factor_kg_per_km
        monthly_vehicle_emissions_kg = weekly_vehicle_emissions_kg * 4.345
        monthly_electricity_emissions_kg = monthly_electricity_kwh * electricity_factor_kg_per_kwh

        total_monthly_kg = monthly_vehicle_emissions_kg + monthly_electricity_emissions_kg
        return Response({
            'vehicle_type': vehicle_type,
            'monthly_estimate_kg_co2e': round(total_monthly_kg, 2),
            'unit': 'kg CO2e / month (demo)',
        })

