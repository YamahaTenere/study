import time
from typing import Callable

from playwright.sync_api import sync_playwright, Playwright, ViewportSize

profile_user5 = "c:/Users/Tenere/AppData/Local/Chromium/profile_user5"
firefox_3 = "c:/Users/Tenere/AppData/Local/Mozilla/Firefox/Profiles/firefox_3/"
extensions_arg = ",".join([
    r"c:/Users/Tenere/AppData/Local/Chromium/extentions/s_proxy_sw",
    r"c:/Users/Tenere/AppData/Local/Chromium/extentions/adblockplus"
])
# anti_fingerprint_js = 'anti.js'

# REALISTIC_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) Gecko/20100101 Firefox/115.0"


def plw_sync(user_profile: str, func: Callable, *args, browser_type='chromium', **kwargs):
    pl = sync_playwright().start()
    if browser_type == "firefox":
        # Настройки для Firefox
        context = pl.firefox.launch_persistent_context(
            user_data_dir=user_profile,
            headless=False,
            args=["--new-instance"],
            firefox_user_prefs={
                # минимальные префы
                "dom.webdriver.enabled": False,
                # "general.useragent.override": REALISTIC_UA,
                "toolkit.telemetry.enabled": False,
                "toolkit.telemetry.unified": False,
                "datareporting.healthreport.uploadEnabled": False,
                # WebRTC минимизация утечек
                "media.peerconnection.ice.default_address_only": True,
                "media.peerconnection.ice.no_host": True,
                # отключаем ненужные фичи, которые могут палить
                "beacon.enabled": False,
                "dom.battery.enabled": False,
                "geo.enabled": False
            },
            viewport=ViewportSize(width=1600, height=1200),
            locale="en-US"
        )
        # подключаем init script (на прототип)
        context.add_init_script(r"""
        // stealth-webdriver-false.js
        try {
          // Устанавливаем на прототип, чтобы не быть own-property
          Object.defineProperty(Navigator.prototype, 'webdriver', {
            get: () => false,
            configurable: true
          });
        } catch (e) {
          // игнорируем ошибки в старых движках
          console.log('webdriver patch failed', e);
        }
        """)


    else:
        context = pl.chromium.launch_persistent_context(
            channel='chromium',
            user_data_dir=user_profile,
            headless=False,
            viewport=ViewportSize(width=1600, height=1200),
            args=[
                "--disable-blink-features=AutomationControlled",
                "--disable-default-apps",
                f"--disable-extensions-except={extensions_arg}",
                f"--load-extension={extensions_arg}",
                "--window-size=1600,1200",
            ],
        )
        # добавляем JS-скрипт, который будет выполняться на каждой странице
        context.add_init_script(anti_detect_js)

    # with open(anti_fingerprint_js, "r", encoding="utf-8") as f:
    #     context.add_init_script(f.read())

    page = context.new_page()
    # закрываем стартовую пустую
    if len(context.pages) > 1:
         context.pages[0].close()
    # TODO сделать как опцию
    page.pause()
    res = func(page, *args, **kwargs)

    page.close()
    context.close()
    pl.stop()
    return res


def some_func(page, n):
    # page.goto("https://deviceandbrowserinfo.com/are_you_a_bot")
    # page.goto("https://bot.sannysoft.com/")
    page.goto("https://pixelscan.net/fingerprint-check")
    # page.goto("https://bot-detector.rebrowser.net/")
    return page.title()


# a = plw_sync(firefox_3, some_func, 5, browser_type='firefox')
a = plw_sync(profile_user5, some_func, 5)
print(a)

# with sync_playwright() as playwright:
#     run(playwright)

# ------------------------------------------------------------------ASYNC  start----------------------------
import asyncio
from playwright.async_api import async_playwright, ViewportSize

async def plw_async(user_profile: str, func, *args, browser_type='chromium', **kwargs):
    async with async_playwright() as pl:
        if browser_type == "firefox":
            # Настройки Firefox
            context = await pl.firefox.launch_persistent_context(
                user_data_dir=user_profile,
                headless=False,
                args=["--new-instance"],
                firefox_user_prefs={
                    "dom.webdriver.enabled": False,
                    "toolkit.telemetry.enabled": False,
                    "toolkit.telemetry.unified": False,
                    "datareporting.healthreport.uploadEnabled": False,
                    "media.peerconnection.ice.default_address_only": True,
                    "media.peerconnection.ice.no_host": True,
                    "beacon.enabled": False,
                    "dom.battery.enabled": False,
                    "geo.enabled": False,
                },
                viewport=ViewportSize(width=1600, height=1200),
                locale="en-US"
            )

            # Добавляем скрипт для маскировки webdriver
            await context.add_init_script("""
            try {
              Object.defineProperty(Navigator.prototype, 'webdriver', {
                get: () => false,
                configurable: true
              });
            } catch (e) {
              console.log('webdriver patch failed', e);
            }
            """)

        else:
            context = await pl.chromium.launch_persistent_context(
                channel='chromium',
                user_data_dir=user_profile,
                headless=False,
                viewport=ViewportSize(width=1600, height=1200),
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--disable-default-apps",
                    f"--disable-extensions-except={extensions_arg}",
                    f"--load-extension={extensions_arg}",
                    "--window-size=1600,1200",
                ],
            )

            # добавляем JS-скрипт, который будет выполняться на каждой странице
            await context.add_init_script(anti_detect_js)

        # создаём новую вкладку
        page = await context.new_page()

        # закрываем стартовую пустую
        if len(context.pages) > 1:
            await context.pages[0].close()

        # если нужно — включаем режим отладки
        # await page.pause()

        # вызываем пользовательскую функцию
        result = await func(page, *args, **kwargs)

        await page.close()
        await context.close()
        return result


# пример вызова
# asyncio.run(plw_async("C:/path/to/profile", my_func, arg1, browser_type="firefox"))
# ------------------------------------------------------------------ASYNC  end----------------------------

# ---------------------------------------------------простой безпрофильный запуск start----------------------------

anti_detect_js = """
try {
  Object.defineProperty(Navigator.prototype, 'userAgentData', {
    get: () => ({
      brands: [
        { brand: "Chromium", version: "139" },
        { brand: "Google Chrome", version: "139" },
        { brand: "Not)A;Brand", version: "24" }
      ],
      mobile: false,
      platform: "Windows"
    }),
    configurable: true
  });
} catch (e) {
  console.log('userAgentData patch failed:', e);
}
"""

with sync_playwright() as p:
    browser = p.chromium.launch(
        channel='chromium',
        headless=False,
        downloads_path="d:\\!!\\",
        args=[
            "--disable-blink-features=AutomationControlled",
            "--disable-default-apps",
            "--window-size=1600,1200",
        ],
    )

    # создаём контекст
    context = browser.new_context()

    # добавляем JS-скрипт, который будет выполняться на каждой странице
    context.add_init_script(anti_detect_js)

    # открываем новую страницу
    page = context.new_page()
    if len(context.pages) > 1:
         context.pages[0].close()
    page.goto("https://playwright.dev")

    # закрываем всё
    context.close()
    browser.close()
# ---------------------------------------------------простой безпрофильный запуск end----------------------------

