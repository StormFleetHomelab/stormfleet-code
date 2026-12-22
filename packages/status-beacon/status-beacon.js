/*
  Status Beacon — generic trigger indicator.
  DISCLAIMER: Provided as-is, with no warranty. You are responsible
  for your own setup. Back up and test first. No liability for
  damage, data loss, or downtime; no support is guaranteed.
  Questions: code@stormrig.net (reviewed as time allows).
  Do not use a status light as a safety indicator.

  Usage:
    const beacon = StatusBeacon.create(document.querySelector("#beacon"), {
      label: "YOUR_MONITOR_NAME",
    });
    beacon.setState("ok");       // steady green
    beacon.setState("warning");  // amber pulse
    beacon.setState("alarm");    // red strobe
    beacon.setState("unknown");  // gray

  Test mode: add ?beacon_test=alarm (or warning / ok / unknown) to
  the page URL. The beacon shows that state, marked TEST, for 60
  seconds, then returns to the live state. Test mode changes only
  this browser view; it sends nothing anywhere.
*/
(function (global) {
  "use strict";

  var STATES = {
    ok: "OK — all monitored checks are up.",
    warning: "WARNING — one check needs attention.",
    alarm: "ALARM — a monitored condition needs attention now.",
    unknown: "UNKNOWN — status data is missing or stale.",
  };

  function normalize(state) {
    return Object.prototype.hasOwnProperty.call(STATES, state)
      ? state
      : "unknown";
  }

  function create(el, options) {
    options = options || {};
    var label = options.label || "Status";
    var liveState = normalize(options.state || "unknown");
    var testTimer = null;

    el.classList.add("status-beacon");
    el.setAttribute("role", "status");
    el.innerHTML =
      '<span class="status-beacon__dome" aria-hidden="true"></span>' +
      '<span class="status-beacon__test" aria-hidden="true">TEST</span>';

    function render(state, isTest) {
      state = normalize(state);
      el.dataset.state = state;
      el.dataset.test = isTest ? "true" : "false";
      var text =
        label + ": " + STATES[state] +
        (isTest ? " (visual test only — not a real alert.)" : "");
      el.title = text;
      el.setAttribute("aria-label", text);
    }

    function setState(state) {
      liveState = normalize(state);
      if (!testTimer) render(liveState, false);
    }

    function startTest(state, seconds) {
      var duration = (seconds || 60) * 1000;
      if (testTimer) clearTimeout(testTimer);
      render(normalize(state), true);
      testTimer = setTimeout(function () {
        testTimer = null;
        render(liveState, false);
        try {
          var url = new URL(global.location.href);
          url.searchParams.delete("beacon_test");
          global.history.replaceState(null, "", url.toString());
        } catch (e) { /* file:// pages may not allow this */ }
      }, duration);
    }

    render(liveState, false);

    // ?beacon_test=alarm|warning|ok|unknown — 60-second visual test.
    try {
      var param = new URLSearchParams(global.location.search).get("beacon_test");
      if (param && STATES[param]) startTest(param, 60);
    } catch (e) { /* no query string available */ }

    return { setState: setState, startTest: startTest };
  }

  global.StatusBeacon = { create: create };
})(window);
