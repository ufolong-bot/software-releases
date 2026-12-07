(() => {
    const route = '/synco/download-stats';
    const links = [...document.querySelectorAll('[data-download-target]')];
    const formatter = new Intl.NumberFormat('zh-CN');
    const sources = new Set(['wechat_moments', 'wechat', 'website', 'search', 'direct', 'other']);
    const lastClick = new Map();
    const visibleCount = new Map();

    function source() {
        const tagged = new URLSearchParams(location.search).get('utm_source');
        if (sources.has(tagged)) return tagged;
        if (!document.referrer) return 'direct';
        const referrer = new URL(document.referrer);
        if (referrer.origin === location.origin) return 'website';
        if (/(^|\.)(weixin\.qq\.com|wechat\.com)$/.test(referrer.hostname)) return 'wechat';
        if (/(^|\.)(baidu\.com|bing\.com|google\.com|sogou\.com|so\.com)$/.test(referrer.hostname)) return 'search';
        return 'other';
    }

    function showCount(link, count) {
        if (!Number.isSafeInteger(count) || count < 0) return;
        if (count < (visibleCount.get(link) ?? 0)) return;
        visibleCount.set(link, count);
        const output = link.parentElement.querySelector('[data-download-count]');
        const prefix = link.dataset.downloadTarget === 'android-apk' ? '下载发起' : '商店跳转';
        output.textContent = `${prefix} ${formatter.format(count)} 次`;
        output.hidden = false;
    }

    const attributedSource = source();
    const readOptions = { credentials: 'omit', referrerPolicy: 'origin' };
    fetch(route, readOptions)
        .then(async response => {
            if (!response.ok) return;
            const { counts } = await response.json();
            for (const link of links) {
                showCount(link, counts?.[link.dataset.downloadTarget]);
            }
        })
        .catch(() => { });

    function record(event) {
        if (!event.isTrusted || event.defaultPrevented || (event.type === 'auxclick' && event.button !== 1)) return;
        const link = event.currentTarget;
        const now = Date.now();
        if (now - (lastClick.get(link) ?? 0) < 1200) return;
        lastClick.set(link, now);
        fetch(route, {
            ...readOptions,
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            keepalive: true,
            body: JSON.stringify({ target: link.dataset.downloadTarget, source: attributedSource }),
        })
            .then(async response => {
                if (response.ok) showCount(link, (await response.json()).count);
            })
            .catch(() => { });
    }

    for (const link of links) {
        link.addEventListener('click', record);
        link.addEventListener('auxclick', record);
    }
})();
