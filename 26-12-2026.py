
import json
import time
import urllib.request
import urllib.error


class APIAnalyzer:

    def __init__(self, url):
        self.url = url
        self.data = None
        self.response_time = 0
        self.status_code = None

    def fetch_data(self):
        try:
            start_time = time.time()

            request = urllib.request.Request(
                self.url,
                headers={"User-Agent": "Python API Analyzer"}
            )

            with urllib.request.urlopen(request, timeout=10) as response:
                self.status_code = response.status
                raw_data = response.read().decode("utf-8")

            self.response_time = time.time() - start_time
            self.data = json.loads(raw_data)

            print("\nAPI data fetched successfully!")
            return True

        except urllib.error.HTTPError as error:
            print("HTTP Error:", error.code)

        except urllib.error.URLError as error:
            print("Connection Error:", error.reason)

        except json.JSONDecodeError:
            print("Invalid JSON response!")

        except TimeoutError:
            print("Request timed out!")

        return False

    def analyze_data(self):
        if self.data is None:
            print("Fetch API data first!")
            return

        print("\n===== API ANALYSIS =====")

        print("Status Code:", self.status_code)
        print("Response Time:", round(self.response_time, 3), "seconds")
        print("Response Type:", type(self.data).__name__)

        if isinstance(self.data, dict):
            print("Total Keys:", len(self.data))
            print("Keys:", list(self.data.keys()))

        elif isinstance(self.data, list):
            print("Total Records:", len(self.data))

            if self.data and isinstance(self.data[0], dict):
                print("Record Fields:", list(self.data[0].keys()))

    def save_data(self):
        if self.data is None:
            print("No data available to save!")
            return

        with open("api_response.json", "w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=4)

        print("Data saved to api_response.json")


def main():
    print("===== API RESPONSE ANALYZER =====")

    url = input("Enter API URL: ").strip()

    analyzer = APIAnalyzer(url)

    if analyzer.fetch_data():
        analyzer.analyze_data()
        analyzer.save_data()


if __name__ == "__main__":
    main()
