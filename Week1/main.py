import os
import requests
from dotenv import load_dotenv
# import webbrowser

# ==========================================
# Load API key from .env
# ==========================================

load_dotenv()

API_KEY = os.getenv("API_KEY")


# ==========================================
# Cat Class
# ==========================================

class Cat:
    """A class used to store cat information."""

    def __init__(self, cat_id, image_url, width, height, breeds):
        self.cat_id = cat_id
        self.image_url = image_url
        self.width = width
        self.height = height
        self.breeds = breeds

    def display(self):
        """Display cat information in a formatted way."""

        print("\n" + "=" * 60)
        print("              THE CAT API - CAT INFORMATION")
        print("=" * 60)

        print(f"Cat ID       : {self.cat_id}")
        print(f"Image URL    : {self.image_url}")
        print(f"Width        : {self.width} pixels")
        print(f"Height       : {self.height} pixels")

        if self.breeds:
            print("\nBreed Information:")

            for breed in self.breeds:
                print(f"  Breed Name  : {breed.get('name', 'Unknown')}")
                print(f"  Origin      : {breed.get('origin', 'Unknown')}")
                print(
                    f"  Temperament : "
                    f"{breed.get('temperament', 'Unknown')}"
                )
        else:
            print("\nBreed Information: Not available")

        print("=" * 60)


# ==========================================
# Function to Get a Random Cat
# ==========================================

def get_random_cat():
    """Retrieve a random cat from The Cat API."""

    url = "https://api.thecatapi.com/v1/images/search"

    headers = {
        "x-api-key": API_KEY
    }

    params = {
        "limit": 1,
        "has_breeds": 1
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=10
    )

    # Check if the API request was successful
    response.raise_for_status()

    # Convert JSON response to Python object
    data = response.json()

    # Debugging line to print the raw response
    # print(f"Raw API Response: {data}")  
        
    # The API returns a list
    cat_data = data[0]

    # Create a Cat object
    cat = Cat(
        cat_id=cat_data.get("id"),
        image_url=cat_data.get("url"),
        width=cat_data.get("width"),
        height=cat_data.get("height"),
        breeds=cat_data.get("breeds", [])
    )

    return cat


# ==========================================
# Main Program
# ==========================================

def main():

    print("=" * 60)
    print("         PUBLIC REST API LAB ASSIGNMENT")
    print("=" * 60)

    print("\nConnecting to The Cat API...")

    try:

        # Call the API function
        cat = get_random_cat()
        
        print("\nData retrieved successfully!")

        cat.display()
        

    except Exception as error:

        print("\nAn error occurred while accessing the API.")


# Run the program
if __name__ == "__main__":
    main()