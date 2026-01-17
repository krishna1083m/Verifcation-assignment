from playwright.sync_api import sync_playwright, TimeoutError


def verify_page(url: str) -> dict:
    try:
        with sync_playwright() as p:
            # 1.  browser
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # 2. Open page
            page.goto(url, timeout=15000)

            # 3. page title verification
            page_title = page.title()

            if "taj mahal" not in page_title.lower():
                browser.close()
                return {
                    "success": False,
                    "reason": "Page title does not contain 'Taj Mahal'",
                    "evidence": {
                        "pageTitle": page_title
                    }
                }

            # 4. Finding infobox table
            infobox = page.query_selector("table.infobox")

            if not infobox:
                browser.close()
                return {
                    "success": False,
                    "reason": "Infobox table not found",
                    "evidence": {}
                }

           # 5. loop for to find location
            rows = infobox.query_selector_all("tr")
            location_text = None

            for row in rows:
                header = row.query_selector("th")
                value = row.query_selector("td")

                if not header or not value:
                    continue

                if header.inner_text().strip().lower() == "location":
                    location_text = value.inner_text().strip()
                    break

            if not location_text:
                browser.close()
                return {
                    "success": False,
                    "reason": "Location field not found in infobox",
                    "evidence": {}
                }

            if "agra" not in location_text.lower():
                browser.close()
                return {
                    "success": False,
                    "reason": "Location does not contain 'Agra'",
                    "evidence": {
                        "location": location_text
                    }
                }

            # 6. PASS
            browser.close()
            return {
                "success": True,
                "reason": "Page title and location verified successfully",
                "evidence": {
                    "pageTitle": page_title,
                    "location": location_text
                }
            }

    except TimeoutError:
        return {
            "success": False,
            "reason": "Page load timed out",
            "evidence": {}
        }

    except Exception as e:
        return {
            "success": False,
            "reason": "Failed to verify page",
            "evidence": {
                "error": str(e)
            }
        }


if __name__ == "__main__":

    test_url = input("Enter the URL: ")
    result = verify_page(test_url)
    print(result)
