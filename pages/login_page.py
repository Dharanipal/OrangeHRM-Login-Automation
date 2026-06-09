class Loginpage:
    def __init__(self,page):
        self.page=page
        self.username_textbox=page.locator("input[name='username']")
        self.password_textbox = page.locator("input[name='password']")
        self.login_button=page.locator("button[type='submit']")

    def login(self,username,password):
          self.username_textbox.fill(username)
          self.password_textbox.fill(password)
          self.login_button.click()