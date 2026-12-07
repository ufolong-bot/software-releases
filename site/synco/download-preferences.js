(() => {
  if (['#android', '#harmony', '#ios'].includes(location.hash)) return;

  function preferredDownload() {
    const { userAgent, userAgentData, platform, maxTouchPoints } = navigator;
    if (/\b(?:OpenHarmony|HarmonyOS|OHOS)\b/i.test(userAgent)) {
      const desktop = /\b(?:PC|Desktop)\b/i.test(userAgent);
      const handheld = /\b(?:Phone|Tablet|Mobile)\b/i.test(userAgent);
      return handheld && !desktop ? 'appgallery' : null;
    }

    // iPadOS Safari can report a Mac user agent in desktop mode.
    if (/\b(?:iPhone|iPad|iPod)\b/i.test(userAgent) ||
        (platform === 'MacIntel' && /\bMacintosh\b/.test(userAgent) && maxTouchPoints > 1)) {
      return 'app-store';
    }

    const android = /\bAndroid\b/i.test(userAgent) || userAgentData?.platform === 'Android';
    const otherDevice = /\b(?:Windows|CrOS|TV|GoogleTV|SmartTV|AFT\w*|Xbox)\b/i.test(userAgent);
    if (android && !otherDevice) {
      return /\bvivo(?:Browser)?\b/i.test(userAgent) ? 'vivo' : 'android-apk';
    }

    return null;
  }

  const preferredTarget = preferredDownload();
  if (!preferredTarget || preferredTarget === 'android-apk') return;

  const platforms = document.querySelector('.download-platforms');
  const recommended = platforms?.querySelector(`[data-download-target="${preferredTarget}"]`);
  const current = platforms?.querySelector('[data-download-target="android-apk"]');
  if (!recommended || !current) return;

  const option = recommended.closest('.download-option');
  option.closest('.download-actions').prepend(option);
  platforms.prepend(option.closest('.download-row'));
  current.classList.add('secondary-button');
  recommended.classList.remove('secondary-button');
})();
