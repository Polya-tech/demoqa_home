from pages.swag_labs import SwagLabs


def test_chek_icon(browser):
    logo = SwagLabs(browser)
    logo.visit()
    assert logo.exist_icon() is True

def test_user_name_field(browser):
    username = SwagLabs(browser)
    username.visit()
    assert username.exist_username_field() is True

def test_password_field(browser):
    password = SwagLabs(browser)
    password.visit()
    assert password.exist_password_field() is True







