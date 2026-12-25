import pytest

from stack_system import BrowserBackSimulator
from errors import EmptyStackError


def test_open_and_back(browser: BrowserBackSimulator):
    msg1 = browser.open("google.com")
    assert msg1 == "Opened google.com"

    msg2 = browser.open("wikipedia.org", title="Wikipedia")
    assert msg2 == "Opened Wikipedia"

    back_msg = browser.back()
    assert back_msg == "Back to google.com"


def test_back_empty_or_single(browser: BrowserBackSimulator):
    with pytest.raises(EmptyStackError):
        browser.back()

    browser.open("example.com")
    with pytest.raises(EmptyStackError):
        browser.back()


def test_back_walks_history_one_page_at_a_time(browser: BrowserBackSimulator):
    browser.open("https://one.example", "One")
    browser.open("https://two.example", "Two")
    browser.open("https://three.example", "Three")

    assert browser.history_depth == 3
    assert browser.current_page is not None
    assert browser.current_page.display_name() == "Three"
    assert browser.back() == "Back to Two"
    assert browser.back() == "Back to One"
    assert browser.history_depth == 1


def test_open_rejects_empty_url(browser: BrowserBackSimulator):
    with pytest.raises(ValueError, match="URL"):
        browser.open("   ")
