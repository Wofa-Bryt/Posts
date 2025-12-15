from django.test import TestCase
from .models import posts   
from django.urls import reverse

class PostModelTest(TestCase):
    def setUp(self):
        posts.objects.create(text="This is a test post.")

    def test_post_creation(self):
        post = posts.objects.get(id=1)
        expected_object_name = f'{post.text}' 
        self.assertEqual(expected_object_name, "This is a test post.")
        
class HomeViewTest(TestCase):
    def setUp(self):
        posts.objects.create(text="This is a test post for view.")

    def test_home_view_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_view_template(self):
        response = self.client.get(reverse('home'))
        self.assertTemplateUsed(response, 'home.html')

    def test_home_view_context(self):
        response = self.client.get(reverse('home'))
        self.assertTrue('posts_list' in response.context)
        self.assertEqual(len(response.context['posts_list']), 1)

# Create your tests here.
