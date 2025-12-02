document.getElementById('checkBtn').addEventListener('click', async () => {
  const message = document.getElementById('message').value.trim();
  if (!message) {
    alert('Enter a message');
    return;
  }
  const res = await fetch('/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message})
  });
  const data = await res.json();
  if (data.error) {
    document.getElementById('result').innerText = data.error;
    return;
  }
  document.getElementById('result').innerHTML = `<strong>Prediction:</strong> ${data.label} ${data.probability ? ' (prob: '+(data.probability.toFixed(2))+')' : ''}`;
  loadHistory();
});

async function loadHistory() {
  const r = await fetch('/history');
  const data = await r.json();
  const container = document.getElementById('history');
  container.innerHTML = '';
  if (data.length === 0) {
    container.innerText = 'No predictions yet.';
    return;
  }
  data.forEach(item => {
    const div = document.createElement('div');
    div.className = 'history-item';
    div.innerHTML = `<div><strong>${item.label}</strong> — ${item.message}</div><div style="font-size:12px;color:#666">${item.created_at}</div>`;
    container.appendChild(div);
  });
}

window.onload = () => loadHistory();

document.getElementById('clearBtn').addEventListener('click', async () => {
  const confirmClear = confirm("Are you sure you want to delete all recent predictions?");
  if (!confirmClear) return;

  const res = await fetch('/clear-history', { method: 'DELETE' });
  const data = await res.json();

  if (data.success) {
    alert('History cleared successfully!');
    loadHistory(); // Refresh the history container
  } else {
    alert('Failed to clear history: ' + (data.error || 'Unknown error'));
  }
});


