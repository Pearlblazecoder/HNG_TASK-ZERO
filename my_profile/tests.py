from django.test import TestCase, Client
from unittest.mock import patch
from datetime import datetime

class ProfileEndpointTests(TestCase):
    
    def setUp(self):
        self.client = Client()
    
    def test_profile_endpoint_success(self):
        mock_fact = "Cats can jump up to 6 times their length."
        
      
        with patch('my_profile.services.CatFactsService.get_random_fact') as mock_cat_fact:
            mock_cat_fact.return_value = {'fact': mock_fact}
            
            response = self.client.get('/me')
            
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response['Content-Type'], 'application/json')
            
            data = response.json()
            
            self.assertEqual(data['status'], 'success')
            self.assertIn('user', data)
            self.assertIn('timestamp', data)
            self.assertIn('fact', data)
            
            user = data['user']
            self.assertIn('email', user)
            self.assertIn('name', user)
            self.assertIn('stack', user)
            
           
            self.assertEqual(data['fact'], mock_fact)
    
    def test_profile_endpoint_cat_api_failure(self):
        with patch('my_profile.services.CatFactsService.get_random_fact') as mock_cat_fact:
            mock_cat_fact.return_value = {'error': 'API unavailable'}
            
            response = self.client.get('/me')
            
            self.assertEqual(response.status_code, 200)
            
            data = response.json()
            self.assertEqual(data['status'], 'success')
            self.assertEqual(data['fact'], 'Unable to fetch cat fact at this time')
    
    def test_timestamp_format(self):
        with patch('my_profile.services.CatFactsService.get_random_fact') as mock_cat_fact:
            mock_cat_fact.return_value = {'fact': 'Test fact'}
            
            response = self.client.get('/me')
            data = response.json()
    
            timestamp = data['timestamp']
            self.assertTrue(timestamp.endswith('Z'))
            try:
                parsed_time = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                self.assertIsNotNone(parsed_time)
            except ValueError:
                self.fail("Timestamp is not in valid ISO 8601 format")
    
    def test_user_profile_structure(self):
        with patch('my_profile.services.CatFactsService.get_random_fact') as mock_cat_fact:
            mock_cat_fact.return_value = {'fact': 'Test fact'}
            
            response = self.client.get('/me')
            data = response.json()
            
            user = data['user']
            required_fields = ['email', 'name', 'stack']
            
            for field in required_fields:
                self.assertIn(field, user)
                self.assertIsInstance(user[field], str)
                self.assertTrue(len(user[field]) > 0)