const container = document.getElementById("matches");


function displayMatches(matches) {

    container.innerHTML = "";

    if (!matches.length) {

        container.textContent = "No live matches currently.";

        return;
    }

    matches.forEach(match => {

        const card = document.createElement("div");

        card.innerHTML = `
            <h3>
                ${match.home_team}
                ${match.home_score}
                -
                ${match.away_score}
                ${match.away_team}
            </h3>

            <p>${match.status}</p>
        `;

        container.appendChild(card);

    });

}


// Establish WebSocket connection

const socket = new WebSocket(
    "ws://localhost:8000/matches/live/ws"
);


socket.onmessage = function(event) {

    const matches = JSON.parse(event.data);

    displayMatches(matches);

};


socket.onopen = function() {

    console.log("Connected to LiveScore");

};


socket.onclose = function() {

    console.log("Connection closed");

};