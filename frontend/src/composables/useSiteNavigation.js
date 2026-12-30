import { nextTick, onBeforeUnmount, onMounted, ref } from "vue";

function pageForPath(pathname) {
  if (/^\/cases\/?$/.test(pathname)) return "cases";
  if (/^\/careers\/?$/.test(pathname)) return "careers";
  if (pathname === "/") return "home";
  return null;
}

function hashTarget() {
  const hash = window.location.hash.slice(1);
  try {
    return hash ? document.getElementById(decodeURIComponent(hash)) : null;
  } catch {
    return null;
  }
}

export function useSiteNavigation() {
  const page = ref(pageForPath(window.location.pathname) ?? "home");
  const scrollPositions = new Map();
  let entryCount = 0;
  let currentEntry;
  let previousScrollRestoration;

  function newEntry() {
    return `${performance.timeOrigin}:${++entryCount}`;
  }

  function saveScroll() {
    scrollPositions.set(currentEntry, { left: window.scrollX, top: window.scrollY });
  }

  function scrollToInitialAnchor() {
    hashTarget()?.scrollIntoView({ behavior: "instant" });
  }

  async function renderLocation(restoreScroll = false) {
    const destinationEntry = currentEntry;
    const nextPage = pageForPath(window.location.pathname) ?? "home";
    const changedPage = nextPage !== page.value;
    page.value = nextPage;
    await nextTick();
    if (destinationEntry !== currentEntry) return;

    const anchor = hashTarget();
    const main = document.querySelector(".site-shell main");
    if (changedPage || anchor) {
      const focusTarget = anchor && anchor.id !== "top" ? anchor : main;
      if (focusTarget && focusTarget.tabIndex < 0) focusTarget.tabIndex = -1;
      focusTarget?.focus({ preventScroll: true });
    }

    const position = restoreScroll ? scrollPositions.get(currentEntry) : null;
    const behavior = changedPage || restoreScroll ? "instant" : "auto";
    if (position) {
      window.scrollTo({ ...position, behavior });
    } else if (anchor && anchor.id !== "top") {
      anchor.scrollIntoView({ behavior });
    } else {
      window.scrollTo({ top: 0, left: 0, behavior });
    }
  }

  function handleClick(event) {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target instanceof Element ? event.target.closest("a[href]") : null;
    if (!link || (link.target && link.target !== "_self") || link.hasAttribute("download")) return;

    const url = new URL(link.href);
    if (url.origin !== window.location.origin || !pageForPath(url.pathname)) return;

    event.preventDefault();
    if (url.href !== window.location.href) {
      saveScroll();
      currentEntry = newEntry();
      window.history.pushState({ echoEntry: currentEntry }, "", url);
    }
    renderLocation();
  }

  function handlePopState(event) {
    saveScroll();
    currentEntry = event.state?.echoEntry ?? newEntry();
    if (!event.state?.echoEntry) {
      window.history.replaceState({ ...event.state, echoEntry: currentEntry }, "");
    }
    renderLocation(true);
  }

  onMounted(() => {
    const { history } = window;
    currentEntry = history.state?.echoEntry ?? newEntry();
    history.replaceState({ ...history.state, echoEntry: currentEntry }, "");
    previousScrollRestoration = history.scrollRestoration;
    history.scrollRestoration = "manual";
    window.addEventListener("popstate", handlePopState);
  });

  onBeforeUnmount(() => {
    window.removeEventListener("popstate", handlePopState);
    window.history.scrollRestoration = previousScrollRestoration;
  });

  return { page, handleClick, scrollToInitialAnchor };
}
