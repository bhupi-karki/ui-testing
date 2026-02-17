from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

#python manage.py test product_app.test_integration.ProductIntegrationTestCase

class ProductIntegrationTestCase(TestCase):
    def test_create_cheap_product(self):
        #Test that a cheap product(price < 100) is not saved via

        response = self.client.post(
            reverse('home'),
            {
                "name": "cheap product",
                "price": "50"
            }
        )
        self.assertEqual(response.status_code, 302) #303:Not found

        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name = 'cheap product')
