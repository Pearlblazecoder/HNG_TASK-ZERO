from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import CatFactsService, ProfileService

class ProfileListView(APIView):
    def get(self, request):
        user_profile = ProfileService.get_user_profile()
        timestamp = ProfileService.get_current_timestamp()
        cat_fact_result = CatFactsService.get_random_fact()
        response_data = ProfileService.build_response_data(
            user_profile, timestamp, cat_fact_result
        )
        
        return Response(response_data, status=status.HTTP_200_OK)