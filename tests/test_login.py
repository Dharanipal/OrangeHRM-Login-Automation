from pages.login_page import Loginpage
from playwright.sync_api import expect
def test_valid_login(page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page=Loginpage(page)
    login_page.login("Admin","admin123")
    expect(page.locator("//h6")).to_have_text("Dhar")