import requests
from datetime import datetime

class CatFactsService:
    BASE_URL = "https://catfact.ninja"
    TIMEOUT = 10 

    @classmethod
    def get_random_fact(cls):
        try:
            response = requests.get(
                f"{cls.BASE_URL}/fact",
                timeout=cls.TIMEOUT
            )
            response.raise_for_status()
            
            data = response.json()
            return {'fact': data.get('fact', 'No fact available')}
            
        except requests.exceptions.Timeout:
            return {'error': 'Cat Facts API timeout'}
            
        except requests.exceptions.ConnectionError:
            return {'error': 'Unable to connect to Cat Facts API'}
            
        except requests.exceptions.HTTPError as e:
            return {'error': f'Cat Facts API error: {e.response.status_code}'}
            
        except Exception as e:
            return {'error': 'Unexpected error fetching cat fact'}


class ProfileService:
    @staticmethod
    def get_user_profile():
        return {
            "email": "imoudoh2025@gmail.com",
            "name": "Imo Emmanuel Udoh",       
            "stack": "Python/Django"    
        }
    
    @staticmethod
    def get_current_timestamp():
        return datetime.utcnow().isoformat() + 'Z'
    
    @staticmethod
    def build_response_data(user_profile, timestamp, cat_fact_result):
        return {
            "status": "success",
            "user": user_profile,
            "timestamp": timestamp,
            "fact": cat_fact_result.get('fact', 'Unable to fetch cat fact at this time')
        }