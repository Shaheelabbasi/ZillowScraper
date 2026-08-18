import asyncio
from playwright_stealth import Stealth
from playwright.async_api import async_playwright
from utils import get_browser,find_press_hold,hold_element
import random
proxies = [
    {"protocol": "socks5", "host": "66.163.118.99", "port": 10006},
    {"protocol": "socks5", "host": "85.122.114.135", "port": 10808},
    {"protocol": "socks4", "host": "139.28.240.201", "port": 1082},
    {"protocol": "socks4", "host": "192.111.129.150", "port": 4145},
    {"protocol": "socks5", "host": "68.71.242.118", "port": 4145},
    {"protocol": "http", "host": "219.65.73.81", "port": 80},
]

async def scrape_profiles(profile_urls):

    async with Stealth().use_async(async_playwright()) as playwright:

        browser =await get_browser(playwright,False,use_proxy=False)

        page = await browser.new_page(
            viewport={"width": 1366, "height": 900}
        )
        

        await page.wait_for_timeout(15000)
        
        results = []

        for index, profile_url in enumerate(profile_urls, start=1):

            print("\n" + "=" * 80)
            print(f"PROFILE {index}/{len(profile_urls)}")
            print(profile_url)
            print("=" * 80)

            try:

                # -------------------------------------------------
                # 1. Open the profile
                # -------------------------------------------------

                response = await page.goto(
                    profile_url,
                    wait_until="domcontentloaded",
                    timeout=12000
                )

                await page.wait_for_timeout(5000)

                print("Loaded:", page.url)
                #print("BODY LENGTH:", (await response.body()))
                

               # errorPage=await response.body()
                if response.status == 403:
                  button = await find_press_hold(page)
                  await hold_element(page, button, seconds=2.5)
                  await page.wait_for_timeout(5000)
                  
                # --------------------------------------------- 
                # 2. Scroll all the way to the bottom
                # -------------------------------------------------

                await page.evaluate("""
                    window.scrollTo(0, document.body.scrollHeight);
                """)

                await page.wait_for_timeout(3000)

                # Sometimes the page loads more content while
                # scrolling, so scroll again.
                await page.evaluate("""
                    window.scrollTo(0, document.body.scrollHeight);
                """)

                await page.wait_for_timeout(2000)

                # -------------------------------------------------
                # 3. Get ALL phone numbers
                # -------------------------------------------------

                phone_links = page.locator('a[href^="tel:"]')

                phones = []

                for i in range(await phone_links.count()):

                    href = await phone_links.nth(i).get_attribute("href")

                    text = await phone_links.nth(i).inner_text()

                    if href:
                        phone = href.replace("tel:", "").strip()

                        if phone not in phones:
                            phones.append(phone)

                # -------------------------------------------------
                # 4. Get ALL email addresses
                # -------------------------------------------------

                email_links = page.locator('a[href^="mailto:"]')

                emails = []

                for i in range(await email_links.count()):

                    href = await email_links.nth(i).get_attribute("href")

                    text = await email_links.nth(i).inner_text()

                    if href:
                        email = href.replace("mailto:", "").strip()

                        # Remove possible mailto parameters
                        email = email.split("?")[0]

                        if email not in emails:
                            emails.append(email)

                # -------------------------------------------------
                # 5. Print what we found
                # -------------------------------------------------

                print("\nPHONES:")

                for phone in phones:
                    print("  ", phone)

                print("\nEMAILS:")

                for email in emails:
                    print("  ", email)

                # -------------------------------------------------
                # 6. Store result
                # -------------------------------------------------

                results.append({
                    "profile_url": profile_url,
                    "phones": phones,
                    "emails": emails
                })

            except Exception as e:

                print("ERROR:", e)

                results.append({
                    "profile_url": profile_url,
                    "phones": [],
                    "emails": [],
                    "error": str(e)
                })
            finally:
                # -------------------------------------------------
                # 7. Random delay after EVERY profile
                # -------------------------------------------------

                delay = random.uniform(5, 10)

                print(
                    f"\nWaiting {delay:.1f} seconds before next profile..."
                )

                await asyncio.sleep(delay)

        await browser.close()

        return results
