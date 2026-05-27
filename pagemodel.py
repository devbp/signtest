import re
from playwright.sync_api import  expect, Page
import pytest
import time


class LoginPage:
    def __init__(self, login_page:Page):
       
        self.login_page=login_page
        ##locator by class name
        self.loginbutton= self.login_page.locator('.btn-text')
        ##locator by class name
        self.password_locator = self.login_page.locator('xpath=//*[@id="password"]')
        self.emailinput_locator= self.login_page.locator("#email")
        self.error_message = self.login_page.locator("#emailError")
        self.forgotpasswordlink= self.login_page.locator("text=Forgot Password?")
        self.header_locator= self.login_page.locator("text=Welcome Back")
        self.remembermecheckbox= self.login_page.locator("#remember")
        self.googleloginbutton= self.login_page.locator(".social-btn google-btn")
        self.githubloginbutton= self.login_page.locator(".social-btn github-btn")
        self.signinbutton= self.login_page.locator('css=button[type="submit"]')
    def validate_page(self):
        self.loginbutton.is_visible()
        self.password_locator.is_visible()
        self.emailinput_locator.is_visible()
        self.error_message.is_visible()
        self.forgotpasswordlink.is_visible()
        self.remembermecheckbox.is_visible()
        self.googleloginbutton.is_visible()
        self.githubloginbutton.is_visible()
        self.signinbutton.is_visible()
        self.login_page.screenshot(path="login_page.png")
        

        expect(self.header_locator).to_be_visible()
        expect(self.header_locator).to_have_text("Welcome Back")


class TestLoginPage:
    
    def test_page_validation(self, open_page: Page) -> None:
        # Rename the fixture to 'page' locally for easier reading
       
        login_page=LoginPage(open_page)
        # Trigger validation error
       
        login_page.validate_page()
       


   