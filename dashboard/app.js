const API_BASE = "http://127.0.0.1:8000";

async function fetchJson(url) {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}

function setText(id, value) {
  const element = document.getElementById(id);
  if (element) {
    element.textContent = String(value);
  }
}

function renderTableRows(containerId, rows, columns) {
  const tbody = document.getElementById(containerId);
  if (!tbody) return;

  if (!rows.length) {
    tbody.innerHTML = `<tr><td class="empty-row" colspan="${columns.length}">No data yet.</td></tr>`;
    return;
  }

  tbody.innerHTML = rows
    .map((row) => `<tr>${columns.map((column) => `<td>${row[column]}</td>`).join("")}</tr>`)
    .join("");
}

async function loadDashboard() {
  try {
    const [summary, pages, events, referrers, devices, utm, scroll, topClicks, sponsors, sessions] = await Promise.all([
      fetchJson(`${API_BASE}/metrics/summary`),
      fetchJson(`${API_BASE}/metrics/pages`),
      fetchJson(`${API_BASE}/metrics/events`),
      fetchJson(`${API_BASE}/metrics/referrers`),
      fetchJson(`${API_BASE}/metrics/devices`),
      fetchJson(`${API_BASE}/metrics/utm`),
      fetchJson(`${API_BASE}/metrics/scroll`),
      fetchJson(`${API_BASE}/metrics/top-clicks`),
      fetchJson(`${API_BASE}/metrics/sponsors`),
      fetchJson(`${API_BASE}/metrics/sessions`),
    ]);

    setText("total-events", summary.total_events);
    setText("total-pageviews", summary.total_pageviews);
    setText("total-sponsor-clicks", summary.total_sponsor_clicks);
    setText("total-newsletter-submits", summary.total_newsletter_submits);

    renderTableRows("pages-table-body", pages, ["page_url", "views"]);
    renderTableRows("events-table-body", events, ["event_type", "count"]);
    renderTableRows("referrers-table-body", referrers, ["referrer_source", "count"]);
    renderTableRows("devices-table-body", devices, ["device_type", "count"]);
    renderTableRows("utm-table-body", utm, ["utm_source", "utm_medium", "utm_campaign", "count"]);
    renderTableRows("scroll-table-body", scroll, ["depth_bucket", "count"]);
    renderTableRows("top-clicks-table-body", topClicks, ["element_identifier", "count"]);
    renderTableRows("sponsors-table-body", sponsors, ["sponsor_name", "sponsor_clicks", "sponsor_ctr"]);

    setText("total-sessions", sessions.total_sessions);
    setText("avg-events-session", sessions.average_events_per_session);
    setText("avg-pageviews-session", sessions.average_pageviews_per_session);
    setText("avg-session-duration", sessions.average_session_duration_seconds);
    setText("bounce-rate", sessions.bounce_rate);
  } catch (error) {
    console.error("Dashboard load error:", error);
    setText("total-events", "Error");
  }
}

loadDashboard();
setInterval(loadDashboard, 5000);
