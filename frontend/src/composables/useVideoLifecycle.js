import { onBeforeUnmount, onMounted, watch } from "vue";

// Pausing alone can leave a discarded player's download running.
export function releaseVideo(video) {
  if (!video) return;
  video.pause();
  video.removeAttribute("src");
  video.load();
}

export function useVideoLifecycle(videoRef) {
  function pauseWhenHidden() {
    if (document.hidden) videoRef.value?.pause();
  }

  function pauseOtherPlayers() {
    for (const video of document.querySelectorAll("video")) {
      if (video !== videoRef.value) video.pause();
    }
  }

  watch(videoRef, (video, previous) => {
    previous?.removeEventListener("play", pauseOtherPlayers);
    releaseVideo(previous);
    video?.addEventListener("play", pauseOtherPlayers);
  }, { flush: "post" });

  onMounted(() => document.addEventListener("visibilitychange", pauseWhenHidden));
  onBeforeUnmount(() => {
    document.removeEventListener("visibilitychange", pauseWhenHidden);
    videoRef.value?.removeEventListener("play", pauseOtherPlayers);
    releaseVideo(videoRef.value);
  });
}
