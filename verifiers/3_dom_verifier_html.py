from bs4 import BeautifulSoup


def verify_from_html(html_string: str) -> dict:

    try:
        # 1. Parse HTML into DOM
        soup = BeautifulSoup(html_string, "html.parser")

        # 2. Extract elements using data-* attributes
        price_element = soup.select_one("[data-price]")
        city_element = soup.select_one("[data-city]")
        bedrooms_element = soup.select_one("[data-bedrooms]")

        # 3. Defensive checks for missing elements
        if not price_element or not city_element or not bedrooms_element:
            return {
                "success": False,
                "reason": "Required elements missing in HTML",
                "evidence": {}
            }

        # 4. Extract raw values
        price = int(price_element.get("data-price"))
        city = city_element.get("data-city").strip()
        bedrooms = int(bedrooms_element.get("data-bedrooms"))

        # 5. Validate constraints
        violations = []

        if price > 3000:
            violations.append("price")

        if city.lower() != "pune":
            violations.append("city")

        if bedrooms != 2:
            violations.append("bedrooms")

        # 6. FAIL case
        if violations:
            return {
                "success": False,
                "reason": "One or more constraints failed",
                "evidence": {
                    "price": price,
                    "city": city,
                    "bedrooms": bedrooms,
                    "violations": violations
                }
            }

        # 7. PASS case
        return {
            "success": True,
            "reason": "All constraints satisfied",
            "evidence": {
                "price": price,
                "city": city,
                "bedrooms": bedrooms
            }
        }

    except Exception as e:
        return {
            "success": False,
            "reason": "Failed to parse HTML",
            "evidence": {
                "error": str(e)
            }
        }


# Manual test (optional)
if __name__ == "__main__":

    file = input("Enter HTML file path: ")

    with open(file, "r", encoding="utf-8") as f:
        html_content = f.read()

    result = verify_from_html(html_content)
    print(result)
