

import csv
import os
from proxies import proxies

def save_results_to_csv(results, filename="zillow_profiles.csv"):
    """
    Append scraped Zillow results to a CSV.

    - Does NOT overwrite existing data.
    - Creates the CSV if it doesn't exist.
    - Adds the header only when the file is new/empty.
    - Skips profiles with no phone AND no email.
    """

    file_exists = (
        os.path.exists(filename)
        and os.path.getsize(filename) > 0
    )

    with open(
        filename,
        "a",
        newline="",
        encoding="utf-8-sig"
    ) as f:

        writer = csv.writer(f)

        # Write header only for a new/empty CSV
        if not file_exists:
            writer.writerow([
                "profile_url",
                "phone_1",
                "phone_2",
                "email_1",
                "email_2"
            ])

        for result in results:

            profile_url = result.get("profile_url", "")

            phones = result.get("phones", [])
            emails = result.get("emails", [])

            # -----------------------------------------
            # Skip if nothing was found
            # -----------------------------------------

            if not phones and not emails:
                print(
                    f"Skipping - no contact details: {profile_url}"
                )
                continue

            # -----------------------------------------
            # Write the result
            # -----------------------------------------

            writer.writerow([
                profile_url,

                phones[0] if len(phones) > 0 else "",
                phones[1] if len(phones) > 1 else "",

                emails[0] if len(emails) > 0 else "",
                emails[1] if len(emails) > 1 else ""
            ])

            print(f"Saved: {profile_url}")

    print(f"\nCSV updated: {filename}")


import random

import random

async def get_browser(playwright, headless=False, use_proxy=False):
    launch_options = {
        "headless": headless
    }

    if use_proxy:
        if not proxies:
            raise ValueError("use_proxy=True but no proxies were provided")

        proxy = random.choice(proxies)

        launch_options["proxy"] = {
            "server": (
                f"{proxy['protocol']}://"
                f"{proxy['host']}:{proxy['port']}"
            )
        }

        print(
            f"Using proxy: "
            f"{proxy['protocol']}://"
            f"{proxy['host']}:{proxy['port']}"
        )
    else:
        print("Using direct connection")

    return await playwright.chromium.launch(**launch_options)

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
import asyncio

async def hold_element(page, element, seconds=2.5):
    box = await element.bounding_box()

    if not box:
        raise RuntimeError("Element has no visible bounding box")

    x = box["x"] + box["width"] / 2
    y = box["y"] + box["height"] / 2

    await page.mouse.move(x, y)
    await page.mouse.down()

    try:
        await asyncio.sleep(seconds)
    finally:
        await page.mouse.up()


async def find_press_hold(page):
    for frame in page.frames:
        paragraphs = frame.locator("p")
        count = await paragraphs.count()

        for i in range(count):
            element = paragraphs.nth(i)

            try:
                text = (await element.inner_text()).strip()

                if "Press" not in text or "Hold" not in text:
                    continue

                visible = await element.is_visible()
                box = await element.bounding_box()

                print(
                    f"Match {i}: "
                    f"text={text!r}, "
                    f"visible={visible}, "
                    f"box={box}"
                )

                # Only accept an element that is actually rendered
                # and has a usable position on the page.
                if visible and box:
                    print("FOUND VISIBLE ELEMENT:", repr(text))
                    return element

            except Exception:
                continue

    raise RuntimeError(
        "Found 'Press & Hold' text, but no visible element with a bounding box."
    )