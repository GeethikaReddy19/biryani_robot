 document.getElementById('send').onclick = async () => {
  const item = document.getElementById('order').value;
  const statusEl = document.getElementById('status');
  statusEl.textContent = 'Sending order...';

  const res = await fetch('/order', {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({ item })
  });
  const { order_id } = await res.json();

  const poll = setInterval(async () => {
    const resp = await fetch(`/status/${order_id}`);
    const { status } = await resp.json();
    statusEl.textContent = status;
    if (status.endsWith('Ready!')) clearInterval(poll);
  }, 2000);
};
