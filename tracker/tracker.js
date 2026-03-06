(function () {
  const API_URL = "http://127.0.0.1:8000/events";
  const SESSION_KEY = "wikisport_analytics_session_id";
  const SCROLL_THRESHOLDS = [25, 50, 75, 100];

  const trackedScrollDepth = new Set();
  const pageStartTime = Date.now();

  function getSessionId() {
    let sessionId = localStorage.getItem(SESSION_KEY);
    if (!sessionId) {
      sessionId = `${Date.now()}-${Math.random().toString(16).slice(2)}`;
      localStorage.setItem(SESSION_KEY, sessionId);
    }
    return sessionId;
  }

  function getDeviceType() {
    const ua = navigator.userAgent.toLowerCase();
    if (/tablet|ipad/.test(ua)) return "tablet";
    if (/mobile|android|iphone|ipod/.test(ua)) return "mobile";
    return "desktop";
  }

  function getReferrerSource() {
    if (!document.referrer) return "direct";
    try {
      return new URL(document.referrer).hostname || "unknown_referrer";
    } catch {
      return "unknown_referrer";
    }
  }

  function getUtmParams() {
    const params = new URLSearchParams(window.location.search);
    return {
      utm_source: params.get("utm_source"),
      utm_medium: params.get("utm_medium"),
      utm_campaign: params.get("utm_campaign"),
      utm_term: params.get("utm_term"),
      utm_content: params.get("utm_content"),
    };
  }

  function commonPayload() {
    const utm = getUtmParams();
    return {
      page_url: window.location.href,
      path: window.location.pathname,
      session_id: getSessionId(),
      referrer: document.referrer || null,
      referrer_source: getReferrerSource(),
      user_agent: navigator.userAgent,
      device_type: getDeviceType(),
      utm_source: utm.utm_source,
      utm_medium: utm.utm_medium,
      utm_campaign: utm.utm_campaign,
      utm_term: utm.utm_term,
      utm_content: utm.utm_content,
    };
  }

  function sendEvent(payload) {
    fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      keepalive: true,
    }).catch(() => {
      // Ignore runtime errors to avoid interrupting page behavior.
    });
  }

  function sendBeaconEvent(payload) {
    const body = JSON.stringify(payload);
    const blob = new Blob([body], { type: "application/json" });
    navigator.sendBeacon(API_URL, blob);
  }

  function trackPageView() {
    sendEvent({
      event_type: "pageview",
      ...commonPayload(),
    });
  }

  function trackClicks() {
    document.addEventListener("click", (event) => {
      const target = event.target.closest("a, button");
      if (!target) return;

      const isLink = target.tagName.toLowerCase() === "a";
      const payload = {
        event_type: isLink ? "link_click" : "button_click",
        ...commonPayload(),
        element_text: (target.innerText || target.textContent || "").trim() || null,
        element_id: target.id || null,
        element_tag: target.tagName.toLowerCase(),
        element_classes: target.className || null,
        target_url: isLink ? target.href || null : null,
      };
      sendEvent(payload);

      const sponsorName = target.dataset.sponsor;
      if (sponsorName) {
        sendEvent({
          event_type: "sponsor_click",
          ...commonPayload(),
          sponsor_name: sponsorName,
          element_text: payload.element_text,
          element_id: payload.element_id,
          element_tag: payload.element_tag,
          element_classes: payload.element_classes,
          target_url: payload.target_url,
        });
      }
    });
  }

  function trackScrollDepth() {
    window.addEventListener("scroll", () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop;
      const scrollHeight = document.documentElement.scrollHeight - window.innerHeight;
      if (scrollHeight <= 0) return;

      const depth = Math.round((scrollTop / scrollHeight) * 100);
      SCROLL_THRESHOLDS.forEach((threshold) => {
        if (depth >= threshold && !trackedScrollDepth.has(threshold)) {
          trackedScrollDepth.add(threshold);
          sendEvent({
            event_type: "scroll_depth",
            ...commonPayload(),
            scroll_depth: threshold,
          });
        }
      });
    });
  }

  function trackNewsletterSubmit() {
    document.addEventListener("submit", (event) => {
      const form = event.target;
      if (!(form instanceof HTMLFormElement)) return;
      if (form.id !== "newsletter-form") return;

      sendEvent({
        event_type: "newsletter_submit",
        ...commonPayload(),
        form_id: form.id,
      });
    });
  }

  function trackTimeOnPage() {
    window.addEventListener("beforeunload", () => {
      const durationSeconds = Math.max(0, Math.round((Date.now() - pageStartTime) / 1000));
      sendBeaconEvent({
        event_type: "time_on_page",
        ...commonPayload(),
        duration_seconds: durationSeconds,
      });
    });
  }

  trackPageView();
  trackClicks();
  trackScrollDepth();
  trackNewsletterSubmit();
  trackTimeOnPage();
})();
