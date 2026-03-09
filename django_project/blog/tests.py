"""
Comprehensive test suite for the Blog application.
"""
import pytest
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Post


@pytest.mark.django_db
class TestPostModel(TestCase):
    """Unit tests for the Post model."""

    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_post_creation(self):
        """Test creating a post."""
        post = Post.objects.create(
            title='Test Post',
            content='Test content',
            author=self.user
        )
        self.assertEqual(post.title, 'Test Post')
        self.assertEqual(post.content, 'Test content')
        self.assertEqual(post.author, self.user)

    def test_post_str_representation(self):
        """Test the string representation of a post."""
        post = Post.objects.create(
            title='Test Post',
            content='Test content',
            author=self.user
        )
        self.assertEqual(str(post), 'Test Post')

    def test_post_default_date(self):
        """Test that post has a default date."""
        post = Post.objects.create(
            title='Test Post',
            content='Test content',
            author=self.user
        )
        self.assertIsNotNone(post.date_posted)
        # Check that the date is within the last minute
        time_diff = timezone.now() - post.date_posted
        self.assertLess(time_diff.total_seconds(), 60)

    def test_post_cascade_delete(self):
        """Test that posts are deleted when user is deleted."""
        post = Post.objects.create(
            title='Test Post',
            content='Test content',
            author=self.user
        )
        post_id = post.id
        self.user.delete()
        self.assertFalse(Post.objects.filter(id=post_id).exists())


@pytest.mark.django_db
class TestBlogViews(TestCase):
    """Unit tests for blog views."""

    def setUp(self):
        """Set up test client."""
        self.client = Client()

    def test_home_view_status_code(self):
        """Test that home view returns 200."""
        response = self.client.get(reverse('blog-home'))
        self.assertEqual(response.status_code, 200)

    def test_home_view_uses_correct_template(self):
        """Test that home view uses the correct template."""
        response = self.client.get(reverse('blog-home'))
        self.assertTemplateUsed(response, 'blog/home.html')

    def test_home_view_context(self):
        """Test that home view has posts in context."""
        response = self.client.get(reverse('blog-home'))
        self.assertIn('posts', response.context)
        self.assertIsInstance(response.context['posts'], list)

    def test_about_view_status_code(self):
        """Test that about view returns 200."""
        response = self.client.get(reverse('blog-about'))
        self.assertEqual(response.status_code, 200)

    def test_about_view_uses_correct_template(self):
        """Test that about view uses the correct template."""
        response = self.client.get(reverse('blog-about'))
        self.assertTemplateUsed(response, 'blog/about.html')

    def test_about_view_context(self):
        """Test that about view has title in context."""
        response = self.client.get(reverse('blog-about'))
        self.assertIn('title', response.context)
        self.assertEqual(response.context['title'], 'About')


@pytest.mark.django_db
@pytest.mark.integration
class TestBlogIntegration(TestCase):
    """Integration tests for the blog application."""

    def setUp(self):
        """Set up test data and client."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_full_post_workflow(self):
        """Test creating and viewing a post."""
        # Create a post
        post = Post.objects.create(
            title='Integration Test Post',
            content='This is a test post for integration testing.',
            author=self.user
        )

        # Verify the post was created
        self.assertEqual(Post.objects.count(), 1)

        # Access home page
        response = self.client.get(reverse('blog-home'))
        self.assertEqual(response.status_code, 200)

        # Verify the post data is accessible
        self.assertEqual(post.title, 'Integration Test Post')
        self.assertEqual(post.author.username, 'testuser')
