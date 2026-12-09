// Choose the mobile edit once. Resizing must not interrupt a visitor's playback.
// Without JavaScript, the landscape video, controls and captions still work.
(() => {
  if (!window.matchMedia('(max-width: 640px)').matches) return;
  for (const video of document.querySelectorAll('video[data-armur-video]')) {
    if (!video.dataset.portraitSrc || !video.dataset.portraitPoster) continue;
    video.src = video.dataset.portraitSrc;
    video.poster = video.dataset.portraitPoster;
    video.width = 720;
    video.height = 1560;
    video.classList.add('armur-video-portrait');
  }
})();
