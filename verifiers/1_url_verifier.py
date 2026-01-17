from urllib.parse import urlparse, parse_qs
def verify_search_url(final_url: str) -> dict:

    REQUIRED_TOKENS = {
        "repo:microsoft/playwright",
        "is:issue",
        "is:open",
        "label:bug",
    }

    try:
        # 1. Parsing
        parsed_url = urlparse(final_url)

        # 2. Parsing query parameters (automatically URL-decodes)
        q_parameter = parse_qs(parsed_url.query)

        # 3. Extracting "type"
        type_values = q_parameter.get("type", [])
        extracted_type = type_values[0] if type_values else None

        if extracted_type != "issues":
            return {
                "success": False,
                "reason": "Missing or incorrect 'type=issues' parameter",
                "evidence": {
                    "type": extracted_type
                }
            }

        # 4. Extracting "q"
        q_values = q_parameter.get("q", [])
        if not q_values:
            return {
                "success": False,
                "reason": "Missing 'q' search parameter",
                "evidence": {}
            }

        # 5. Spliting  search query into tokens
        q_string = q_values[0]
        tokens = set(q_string.split())

        # 6. Checking for  required tokens
        missing_tokens = REQUIRED_TOKENS - tokens
        # print(missing_tokens)
        if missing_tokens:
            return {
                "success": False,
                "reason": "Required search tokens missing",
                "evidence": {
                    "tokensFound": sorted(tokens),
                    "missingTokens": sorted(missing_tokens)
                }
            }

        # 7. Extracting repo
        repo_token = None
        for token in tokens:
            if token.startswith("repo:"):
                repo_token=token


        extracted_repo = None
        if repo_token is not None:
            extracted_repo = repo_token.split("repo:")[1]
        # extracted_repo = (
        #      repo_token.split("repo:")[1] if repo_token else None
        #  )

        # 8. PASS
        return {
            "success": True,
            "reason": "URL query contains all required search constraints",
            "evidence": {
                "repo": extracted_repo,
                "type": extracted_type,
                "tokensFound": sorted(tokens)
            }
        }

    except Exception as e:
        return {
            "success": False,
            "reason": "Failed to parse URL",
            "evidence": {
                "error": str(e)
            }
        }



if __name__ == "__main__":
    test_url = input("enter the URL: ")

    print(verify_search_url(test_url))
