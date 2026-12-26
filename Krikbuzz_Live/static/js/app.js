const matches = {};
document.querySelectorAll(".match-card").forEach(card => {
  card.querySelector(".details-btn").addEventListener("click", async () => {
    const id = card.dataset.id;
    const res = await fetch(`/api/match/${id}`);
    const data = await res.json();
    alert(`${data.team1} vs ${data.team2}\n${data.score1} (${data.overs1} overs)\n${data.key_note}`);
  });
});
document.getElementById("askBtn").addEventListener("click", async () => {
  const btn = document.getElementById("askBtn");
  const answer = document.getElementById("answer");
  const matchId = document.getElementById("matchSelect").value;
  const question = document.getElementById("question").value;
  btn.disabled = true; btn.textContent = "Thinking...";
  answer.innerHTML = "<span class='answer-star'>✦</span><p>Preparing your match insight...</p>";
  try {
    const matchResponse = await fetch(`/api/match/${matchId}`);
    const match = await matchResponse.json();
    const response = await fetch("/api/insight", {
      method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({match, question})
    });
    const data = await response.json();
    answer.innerHTML = "";
    const star = document.createElement("span"); star.className = "answer-star"; star.textContent = "✦";
    const p = document.createElement("p"); p.textContent = data.insight;
    answer.append(star,p);
  } catch (e) {
    answer.textContent = "Unable to generate an insight. Please try again.";
  } finally { btn.disabled = false; btn.innerHTML = 'Generate insight <span>→</span>'; }
});