import pytest


@pytest.mark.parametrize("url,title", [('https://habr.com/ru/feed/', "Публикации / Моя лента / Хабр"),
                                       ('https://selenium.dev/', "Selenium")])
def test_mobile_selenium(driver_mobile, url, title):
    url = "https://habr.com/ru/feed/"
    driver_mobile.get(url)
    # time.sleep(3)
    title = "Публикации / Моя лента / Хабр"

    assert driver_mobile.title == title, f"Assertion error: Waiting title {title}, but got{driver_mobile.title}"
    assert driver_mobile.current_url == url, f"Assertion error: Waiting url {url}, but got{driver_mobile.current_url}"
