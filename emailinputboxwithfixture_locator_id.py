import re
from playwright.sync_api import  expect, Page
import pytest
import time



class TestDragAndDrop:
    
    def test_when_email_is_not_filled(self, login_page: Page) -> None:
        # Rename the fixture to 'page' locally for easier reading
        page = login_page
        
        # Trigger validation error
        page.locator('.btn-text').click()
        
        # Assertions
        error_message = page.locator("#emailError")  # "id=emailError" or simplified standard "#emailError"
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Email address is required")


    def test_when_email_is_invalid(self, login_page: Page) -> None:
        page = login_page
        
        # Fill an invalid email format
        page.locator("#email").fill("toyou.devgmail.com")
        page.locator('.btn-text').click()
        
        # Assertions
        error_message = page.locator("#emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Please enter a valid email address")

    def test_hearder_text(self, login_page: Page) -> None:
        page = login_page
        header_locator = page.locator("text=Welcome Back")
        expect(header_locator).to_be_visible()
        #expect(header_locator).to_have_text("Glassmorphism Login Form") 


    def test_password_input(self, login_page: Page) -> None:
        page = login_page
        password_locator = page.locator('xpath=//*[@id="password"]')
        expect(password_locator).to_be_visible()
        password_locator.fill("mysecretpassword")
        expect(password_locator).to_have_value("mysecretpassword")       

    def test_checkbox(self, login_page: Page) -> None:
        page = login_page
        #checkbox_locator = page.locator('xpath=//*[@id="remember"]')
        checkbox_locator = page.locator("#remember")  # More specific locator using ID
        #checkbox_locator = page.locator('input[type=\"checkbox\"]#remember')  # More specific locator

        #expect(checkbox_locator).to_be_visible()
        checkbox_locator.check()
        expect(checkbox_locator).to_be_checked()    