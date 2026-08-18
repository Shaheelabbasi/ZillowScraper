# Install:
# pip install playwright playwright-stealth
# playwright install chromium

import asyncio
from playwright_stealth import Stealth
from playwright.async_api import async_playwright
from profiles import scrape_profiles
from utils import save_results_to_csv
import csv
import os
MAIN_URL = (
    "https://www.zillow.com/professionals/"
    "real-estate-agent-reviews/"
    "?name=The+MPH+Team&page=2&isTopAgent=true"
)


async def main():
    async with Stealth().use_async(async_playwright()) as playwright:

        # browser = await playwright.chromium.launch(
        #     headless=False
        # )

        # page = await browser.new_page(
        #     viewport={"width": 1366, "height": 900}
        # )

        # print("Opening results page...")

        # await page.goto(
        #     MAIN_URL,
        #     wait_until="domcontentloaded",
        #     timeout=100000
        # )

        # await page.wait_for_timeout(10000)

        # # -----------------------------------------
        # # STEP 1:
        # # Find ALL profile links on this page
        # # -----------------------------------------

        # links = page.locator('a[href*="/profile/"]')

        # count = await links.count()

        # print(f"\nFound {count} profile links\n")

        profile_urls  = [
    #"https://www.zillow.com/profile/theclarkteamkw",
   # "https://www.zillow.com/profile/themedinateamrealty",
   # "https://www.zillow.com/profile/yhteam",
    "https://www.zillow.com/profile/kevinandalli",
    "https://www.zillow.com/profile/goodrichteam",
    "https://www.zillow.com/profile/TheAdvantageTeam2000",
    "https://www.zillow.com/profile/The%20Prudhomme%20Team",
    "https://www.zillow.com/profile/theindianateam",
    "https://www.zillow.com/profile/TheRhodesTeamDFW",
    "https://www.zillow.com/profile/The%20Burks%20Team",
    "https://www.zillow.com/profile/HiltonHeadProperties",
    "https://www.zillow.com/profile/TheAuerTeam",
    "https://www.zillow.com/profile/TheBloodTeam",
    "https://www.zillow.com/profile/ChristieCannon1",
    "https://www.zillow.com/profile/theroyalteamva",
]

        # for i in range(count):

        #     href = await links.nth(i).get_attribute("href")

        #     if not href:
        #         continue

        #     # Make absolute URL
        #     if href.startswith("/"):
        #         href = "https://www.zillow.com" + href

        #     # Remove duplicate URLs
        #     if href not in profile_urls:
        #         profile_urls.append(href)

        # -----------------------------------------
        # PRINT THE PROFILE URLS
        # -----------------------------------------

        # print("=" * 70)
        # print("PROFILE URLS")
        # print("=" * 70)

        # for i, url in enumerate(profile_urls, start=1):
        #     print(f"{i}. {url}")

        # print("=" * 70)
        # print(f"Total unique profiles: {len(profile_urls)}")

        # await browser.close()
        
        results = await scrape_profiles(profile_urls)

        csv_file = "zillow_profiles.csv"
        save_results_to_csv(results)
        
        

if __name__ == "__main__":
    asyncio.run(main())