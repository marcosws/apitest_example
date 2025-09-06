import pytest
import requests
import logging
import os
from datetime import datetime

# Configure logging
log_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'application.log')

# Create logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Create formatter
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# Create file handler
file_handler = logging.FileHandler(log_file)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# Create console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Add handlers to logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)

BASE_URL = "https://jsonplaceholder.typicode.com"  # Example API for testing

def test_get_posts():
    """Test GET request to fetch posts"""
    logger.info("Starting test: GET all posts")
    try:
        response = requests.get(f"{BASE_URL}/posts")
        logger.info(f"Response status code: {response.status_code}")
        assert response.status_code == 200
        posts = response.json()
        logger.info(f"Retrieved {len(posts)} posts")
        assert len(posts) > 0
        logger.info("Test completed successfully")
    except Exception as e:
        logger.error(f"Test failed: {str(e)}")
        raise

def test_get_single_post():
    """Test GET request to fetch a single post"""
    post_id = 1
    logger.info(f"Starting test: GET single post with id {post_id}")
    try:
        response = requests.get(f"{BASE_URL}/posts/{post_id}")
        logger.info(f"Response status code: {response.status_code}")
        assert response.status_code == 200
        post = response.json()
        logger.info(f"Retrieved post: {post}")
        assert post["id"] == post_id
        logger.info("Test completed successfully")
    except Exception as e:
        logger.error(f"Test failed: {str(e)}")
        raise

def test_create_post():
    """Test POST request to create a new post"""
    new_post = {
        "title": "Test Post",
        "body": "This is a test post",
        "userId": 1
    }
    logger.info(f"Starting test: CREATE post with data {new_post}")
    try:
        response = requests.post(f"{BASE_URL}/posts", json=new_post)
        logger.info(f"Response status code: {response.status_code}")
        assert response.status_code == 201
        created_post = response.json()
        logger.info(f"Created post: {created_post}")
        assert created_post["title"] == new_post["title"]
        logger.info("Test completed successfully")
    except Exception as e:
        logger.error(f"Test failed: {str(e)}")
        raise

def test_update_post():
    """Test PUT request to update a post"""
    post_id = 1
    updated_post = {
        "title": "Updated Post",
        "body": "This is an updated post",
        "userId": 1
    }
    logger.info(f"Starting test: UPDATE post {post_id} with data {updated_post}")
    try:
        response = requests.put(f"{BASE_URL}/posts/{post_id}", json=updated_post)
        logger.info(f"Response status code: {response.status_code}")
        assert response.status_code == 200
        result = response.json()
        logger.info(f"Updated post: {result}")
        assert result["title"] == updated_post["title"]
        logger.info("Test completed successfully")
    except Exception as e:
        logger.error(f"Test failed: {str(e)}")
        raise

def test_delete_post():
    """Test DELETE request to remove a post"""
    post_id = 1
    logger.info(f"Starting test: DELETE post {post_id}")
    try:
        response = requests.delete(f"{BASE_URL}/posts/{post_id}")
        logger.info(f"Response status code: {response.status_code}")
        assert response.status_code == 200
        logger.info("Test completed successfully")
    except Exception as e:
        logger.error(f"Test failed: {str(e)}")
        raise
