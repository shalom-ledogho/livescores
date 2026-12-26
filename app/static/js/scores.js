async function updateScores() {

    const response = await fetch("/matches/live");

    const data = await response.json();

    console.log(data);

}

updateScores();

setInterval(updateScores, 30000);