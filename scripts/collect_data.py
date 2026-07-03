"""
Сбор данных конкурентов в data/: полностраничный скриншот (PNG) + PDF-версия лендинга.

Запуск: ./venv/bin/python scripts/collect_data.py
"""
import base64
import sys
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

sys.path.insert(0, str(Path(__file__).parent.parent))

COMPETITORS = {
    "noboring_finance": "https://noboring-finance.ru",
    "fintablo": "https://fintablo.ru",
    "planfact": "https://planfact.io",
    "adesk": "https://adesk.ru",
    "finolog": "https://finolog.ru",
}

DATA_DIR = Path(__file__).parent.parent / "data"


def make_driver() -> webdriver.Chrome:
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    )
    return webdriver.Chrome(options=options)


def capture(driver: webdriver.Chrome, name: str, url: str) -> None:
    print(f"→ {name}: {url}")
    driver.set_window_size(1440, 1000)
    driver.get(url)
    driver.implicitly_wait(10)
    driver.execute_script("return document.readyState")

    # Полностраничный скриншот: растягиваем окно на высоту документа (максимум 8000px)
    height = driver.execute_script("return document.body.scrollHeight") or 1000
    driver.set_window_size(1440, min(height, 8000))
    png_path = DATA_DIR / f"{name}.png"
    driver.save_screenshot(str(png_path))
    print(f"  скриншот: {png_path.name} ({png_path.stat().st_size // 1024} КБ)")

    # PDF-версия страницы через CDP
    pdf = driver.execute_cdp_cmd("Page.printToPDF", {"printBackground": True})
    pdf_path = DATA_DIR / f"{name}.pdf"
    pdf_path.write_bytes(base64.b64decode(pdf["data"]))
    print(f"  PDF: {pdf_path.name} ({pdf_path.stat().st_size // 1024} КБ)")


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    driver = make_driver()
    errors = []
    try:
        for name, url in COMPETITORS.items():
            try:
                capture(driver, name, url)
            except Exception as e:
                errors.append((name, str(e)))
                print(f"  ✗ ошибка: {e}")
    finally:
        driver.quit()

    print(f"\nГотово. Ошибок: {len(errors)}")
    for name, err in errors:
        print(f"  {name}: {err[:200]}")


if __name__ == "__main__":
    main()
