import time
from datetime import datetime
from playwright.sync_api import sync_playwright

APP_URL = "https://https://rajeevchugh71-badminton-buddies-badminton-app-kdxxkc.streamlit.app"
CHECK_EVERY_MINUTES = 30  # How often to check (in minutes)


def log(message: str):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{now}] {message}")


def check_and_wake_app():
    log(f"Checking {APP_URL} ...")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 1280, "height": 800})

            page.goto(APP_URL, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(4000)

            wake_button = page.get_by_role("button", name="Yes, get this app back up!")

            if wake_button.count() > 0 and wake_button.first.is_visible():
                log("App is sleeping. Clicking 'Yes, get this app back up!'...")
                wake_button.first.click()

                # Wait a bit so Streamlit has time to start booting the app
                page.wait_for_timeout(15000)
                log("Wake-up button clicked!")
            else:
                log("App is already awake (or loading normally).")

            browser.close()
    except Exception as e:
        log(f"Error while checking app: {e}")


def main():
    log("Started Badminton App wake-up monitor.")
    while True:
        check_and_wake_app()
        sleep_seconds = CHECK_EVERY_MINUTES * 60
        log(f"Sleeping for {CHECK_EVERY_MINUTES} minutes...")
        time.sleep(sleep_seconds)


if __name__ == "__main__":
    main()