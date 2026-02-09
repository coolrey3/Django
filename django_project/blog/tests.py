"""
Comprehensive tests for the blog application.
"""

import pytest
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Post


@pytest.mark.django_db
class TestPostModel:
    """Unit tests for the Post model."""

    def test_post_creation(self):
        """Test that a post can be created successfully."""
        user = User.objects.create_user(username="testuser", password="testpass123")
        post = Post.objects.create(
            title="Test Post",
            content="Test content for the post.",
            author=user,
            date_posted=timezone.now(),
        )
        assert post.title == "Test Post"
        assert post.content == "Test content for the post."
        assert post.author == user
        assert str(post) == "Test Post"

    def test_post_str_method(self):
        """Test the __str__ method returns the post title."""
        user = User.objects.create_user(username="testuser", password="testpass123")
        post = Post.objects.create(
            title="My Test Title", content="Some content", author=user
        )
        assert str(post) == "My Test Title"

    def test_post_default_date(self):
        """Test that date_posted defaults to current time."""
        user = User.objects.create_user(username="testuser", password="testpass123")
        before = timezone.now()
        post = Post.objects.create(title="Test", content="Content", author=user)
        after = timezone.now()
        assert before <= post.date_posted <= after

    def test_post_cascade_delete(self):
        """Test that deleting a user cascades to their posts."""
        user = User.objects.create_user(username="testuser", password="testpass123")
        post = Post.objects.create(title="Test", content="Content", author=user)
        post_id = post.id

        user.delete()
        assert not Post.objects.filter(id=post_id).exists()


class TestBlogViews(TestCase):
    """Integration tests for blog views."""

    def setUp(self):
        """Set up test client and test data."""
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")

    def test_home_view_status_code(self):
        """Test that the home view returns a 200 status code."""
        response = self.client.get(reverse("blog-home"))
        self.assertEqual(response.status_code, 200)

    def test_home_view_uses_correct_template(self):
        """Test that the home view uses the correct template."""
        response = self.client.get(reverse("blog-home"))
        self.assertTemplateUsed(response, "blog/home.html")

    def test_home_view_contains_posts(self):
        """Test that the home view context contains posts."""
        response = self.client.get(reverse("blog-home"))
        self.assertIn("posts", response.context)
        self.assertIsInstance(response.context["posts"], list)

    def test_about_view_status_code(self):
        """Test that the about view returns a 200 status code."""
        response = self.client.get(reverse("blog-about"))
        self.assertEqual(response.status_code, 200)

    def test_about_view_uses_correct_template(self):
        """Test that the about view uses the correct template."""
        response = self.client.get(reverse("blog-about"))
        self.assertTemplateUsed(response, "blog/about.html")

    def test_about_view_has_title(self):
        """Test that the about view context contains a title."""
        response = self.client.get(reverse("blog-about"))
        self.assertIn("title", response.context)
        self.assertEqual(response.context["title"], "About")


@pytest.mark.django_db
class TestBlogUrls:
    """Unit tests for URL routing."""

    def test_home_url_resolves(self):
        """Test that the home URL resolves correctly."""
        url = reverse("blog-home")
        assert url == "/"

    def test_about_url_resolves(self):
        """Test that the about URL resolves correctly."""
        url = reverse("blog-about")
        assert url == "/about/"


@pytest.mark.integration
@pytest.mark.django_db
class TestBlogIntegration:
    """Integration tests for the blog app."""

    def test_full_blog_workflow(self):
        """Test creating a post and viewing it in the home page."""
        # Create a user and post
        user = User.objects.create_user(username="testuser", password="testpass123")
        Post.objects.create(title="Integration Test Post", content="Test content", author=user)

        # Access the home page
        client = Client()
        response = client.get(reverse("blog-home"))

        # Verify the response
        assert response.status_code == 200
        assert "posts" in response.context
