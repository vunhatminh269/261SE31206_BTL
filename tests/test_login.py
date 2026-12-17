from pages.login_page import LoginPage


def test_microsoft_sign_in_displays_development_notice(browser, base_url):
    status = LoginPage(browser, base_url).open().show_microsoft_notice()

    assert "Tính năng đang phát triển" in status.text
