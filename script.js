// College locations
const collegeLocations = {
  "main entrance": [11.081416316573366, 77.13457221934502],
  oat: [11.080812118199452, 77.13598896341631],
  library: [11.080412953639538, 77.13627368647292],
  auditorium: [11.081005712814887, 77.13639571064004],
  foodcourt: [11.081049557313596, 77.13681830594692],
  iqac: [11.080524719771212, 77.13592591759664],
  "kpr college of arts, science, and research": [11.0815, 77.1365],
};

// Text-to-Speech function
function speak(text) {
  const synth = window.speechSynthesis;
  const utterance = new SpeechSynthesisUtterance(text);
  synth.speak(utterance);
  console.log("Speaking:", text);
}

// Function to create a 3D map
function create3DMap(destination = null) {
  const lats = Object.values(collegeLocations).map((coords) => coords[0]);
  const lons = Object.values(collegeLocations).map((coords) => coords[1]);
  const names = Object.keys(collegeLocations);

  // Highlight the destination if specified
  const markerColors = names.map((name) => (name === destination ? "red" : "blue"));

  // Create a 3D scatter plot using Plotly
  const trace = {
    x: lons,
    y: lats,
    z: Array(names.length).fill(1), // Flat plane for visualization
    text: names,
    mode: "markers+text",
    marker: {
      size: 8,
      color: markerColors,
    },
    textposition: "top center",
    type: "scatter3d",
  };

  const layout = {
    title: `3D Map of College${destination ? " - " + destination : ""}`,
    scene: {
      xaxis: { title: "Longitude" },
      yaxis: { title: "Latitude" },
      zaxis: { title: "Elevation", range: [0, 5] },
    },
    height: 700,
  };

  const data = [trace];

  Plotly.newPlot("mapContainer", data, layout);
}

// Text-based assistant function
function textBasedAssistant() {
  console.log("Hello! I am your assistant. Type 'exit' to quit.");
  speak("Hello! I am your assistant. Type 'exit' to quit.");

  // Event listener for user input
  document.getElementById("inputForm").addEventListener("submit", (e) => {
    e.preventDefault();

    const userInput = document.getElementById("userInput").value.toLowerCase().trim();
    document.getElementById("userInput").value = "";

    if (userInput === "exit" || userInput === "bye") {
      console.log("Goodbye!");
      speak("Goodbye!");
      return;
    }

    if (userInput.startsWith("navigate to")) {
      const destination = userInput.replace("navigate to", "").trim();

      if (collegeLocations[destination]) {
        speak(`Navigating to ${destination}. Generating 3D map.`);
        create3DMap(destination);
      } else {
        console.log("Sorry, I couldn't find that location.");
        speak("Sorry, I couldn't find that location.");
      }
    } else {
      console.log("I'm sorry, I didn't understand that.");
      speak("I'm sorry, I didn't understand that.");
    }
  });
}

// Run the assistant when the page loads
document.addEventListener("DOMContentLoaded", () => {
  textBasedAssistant();
});
