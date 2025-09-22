from flask import Flask, render_template, request, redirect, url_for, render_template_string
import folium
import os
import pyttsx3
import threading
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Updated college locations with new points
college_locations = {
    "main entrance": [11.081416316573366, 77.13457221934502],
    "zigzag": [11.081078913708385, 77.13556915195993],
    "auditorium": [11.081004054288174, 77.13636936525096],
    "foodcourt": [11.081049557313596, 77.13681830594692],
    "reception": [11.080576774413563, 77.13482322216183],
    "kpr college of arts, science, and research": [11.0815, 77.1365]
}

# Ensure 'static' folder exists
if not os.path.exists("static"):
    os.makedirs("static")


def speak(text):
    """Convert text to speech asynchronously."""
    logging.info(f"Speaking: {text}")
    t = threading.Thread(target=lambda: (engine.say(text), engine.runAndWait()))
    t.start()


def create_college_map(destination=None):
    """Generate a map highlighting all college locations."""
    map_file = "static/college_map.html"
    m = folium.Map(location=[11.081, 77.135], zoom_start=17)  # Centered near college

    for name, coords in college_locations.items():
        folium.Marker(
            coords,
            tooltip=name,
            popup=name,
            icon=folium.Icon(color="blue" if name != destination else "red"),
        ).add_to(m)

    m.save(map_file)
    return map_file


def get_google_maps_url(destination):
    """Generate Google Maps navigation URL."""
    if destination in college_locations:
        lat, lon = college_locations[destination]
        return f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"
    return None


@app.route("/")
def index():
    create_college_map()  # Generate default map
    return render_template_string(
        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>College Navigation</title>
        </head>
        <body>
            <h1>College Navigation System</h1>
            <form action="/navigate" method="post">
                <label for="destination">Select Destination:</label>
                <select name="destination">
                    {% for college in colleges %}
                        <option value="{{ college }}">{{ college }}</option>
                    {% endfor %}
                </select>
                <br><br>
                <label for="mode">Navigation Mode:</label>
                <select name="mode">
                    <option value="offline">Offline Map</option>
                    <option value="google">Google Maps</option>
                </select>
                <br><br>
                <input type="submit" value="Navigate">
            </form>
            <h2>Map View</h2>
            <iframe src="{{ url_for('static', filename='college_map.html') }}" width="100%" height="500px"></iframe>
        </body>
        </html>
        """,
        colleges=college_locations.keys(),
    )


@app.route("/navigate", methods=["POST"])
def navigate():
    destination = request.form.get("destination")
    mode = request.form.get("mode")

    if destination in college_locations:
        speak(f"Navigating to {destination}.")  # Speech runs in background

        if mode == "google":
            google_maps_url = get_google_maps_url(destination)
            if google_maps_url:
                return redirect(google_maps_url)  # Opens Google Maps immediately
        
        elif mode == "offline":
            map_file = create_college_map(destination)
            return render_template_string(
                """
                <!DOCTYPE html>
                <html lang="en">
                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport" content="width=device-width, initial-scale=1.0">
                    <title>Offline College Map</title>
                </head>
                <body>
                    <h1>Offline College Map</h1>
                    <iframe src="{{ url_for('static', filename='college_map.html') }}" width="100%" height="600px"></iframe>
                    <br><br>
                    <a href="/">Go Back</a>
                </body>
                </html>
                """,
                map_file=map_file,
            )
    
    return "Location not found", 404


if __name__ == "__main__":
    app.run(debug=True)
