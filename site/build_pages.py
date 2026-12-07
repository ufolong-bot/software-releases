"""Build the public software catalog and guides. No dependencies or private data."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
GH = 'https://github.com/ufolong-bot/software-releases'
WIN = GH + '/releases/download/epaper-windows-v0.9.0-rc3/'
MAC = GH + '/releases/download/epaper-macos-v1.0.2/'
APPLE = 'https://apps.apple.com/cn/app/id6833267692'
# Verified on Huawei's public listing: Synco, developer 郭瑞, 1.3, HarmonyOS 5+.
HUAWEI = 'https://appgallery.huawei.com/app/detail?id=com.ufolong.synco'
VIVO = 'https://h5.appstore.vivo.com.cn/#/details?search_word=synco%20%E5%85%89%E5%BD%B1&search_action=0&origin_word&app_id=5549732&app_pos=1&source=5&appId=5549732&frompage=searchResultApp&listpos=1'

PRODUCTS = {
    'epaper-assistant': {
        'name': '电子纸助手', 'short_name': '电子纸助手', 'icon': 'icon.png',
        'lead': '在电脑上，把电子纸里的 PDF 整理好。',
        'description': '通过 USB 数据线连接 Sony DPT 和富士通 QUADERNO，在电脑上浏览目录、传输 PDF 乐谱、整理书籍与工作文档。',
        'platforms': [('windows', 'Windows', '0.9.0-rc3 · 候选版'), ('mac', 'Mac', '1.0.2 · 预览版'), ('ios', 'iOS', None), ('android', '安卓', None), ('harmony', '鸿蒙', None)],
        'features': [('传输与整理', '上传和下载 PDF，浏览文件夹、搜索当前目录、新建文件夹、重命名和删除。'), ('熟悉的文件操作', 'PDF 支持剪切、复制、粘贴。剪切后文件名变灰；移动时逐层选择目标文件夹，遇同名文件先询问是否覆盖。'), ('预览与打开', '选中 PDF 即可预览，双击在电脑上打开副本。电脑上的编辑不会自动传回电子纸。')],
    },
    'synco': {
        'name': 'Synco 切分光影节拍器', 'short_name': 'Synco', 'icon': 'synco.png',
        'lead': '用节拍声和同步光影，练习节奏。',
        'description': '为日常练琴与节奏训练提供声音和光影提示，可调整速度、拍数、细分和逐拍重音。',
        'platforms': [('ios', 'iOS / iPadOS', '1.3 · App Store'), ('android', '安卓', '1.3 · 构建 9'), ('harmony', '鸿蒙', '1.3 · 华为应用市场' if HUAWEI else None)],
        'features': [('跟随曲目调整', '调整节拍速度、拍数、细分和逐拍重音，让节奏训练适应正在练习的曲目。'), ('用声音与光影提示节拍', '同步的光影帮助观察节拍与重音；在设置中选择音色、配色和光影样式。'), ('基础节拍离线使用', '首页基础节拍可离线使用。完整设置可通过免费邀请码解锁；各平台资格与恢复方式以应用内说明为准。')],
    },
}

def write(path, content):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')

def shell(title, description, body, slug=None, active='intro'):
    prefix = '../' if slug else './'
    name = PRODUCTS[slug]['name'] if slug else '软件下载'
    nav = ''
    crumb = ''
    intro = bool(slug and active=='intro')
    product_style = '<link rel="stylesheet" href="../assets/product-v1.css">' if intro else ''
    home_nav = f'<nav aria-label="网站导航"><a href="{prefix}">返回主站</a></nav>' if slug else ''
    if slug:
        items = [('intro', './', '软件介绍'), ('downloads', 'download.html', '版本下载'), ('guide', 'guide.html', '使用与安装'), ('copyright', 'copyright.html', '版权说明')]
        nav = '<nav class="product-nav" aria-label="软件页面">' + ''.join(f'<a href="{url}"'+(' aria-current="page"' if key==active else '')+f'>{label}</a>' for key,url,label in items) + '</nav>'
        current = next(label for key,_,label in items if key == active)
        crumb = '<nav class="breadcrumb" aria-label="当前位置"><a href="../">软件目录</a><span aria-hidden="true">/</span>'
        crumb += ('<span aria-current="page">'+escape(name)+'</span>') if active=='intro' else ('<a href="./">'+escape(name)+'</a><span aria-hidden="true">/</span><span aria-current="page">'+current+'</span>')
        crumb += '</nav>'
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(description, quote=True)}"><title>{escape(title)} · piano.com.cn</title>
<link rel="stylesheet" href="{prefix}assets/catalog-v3.css">{product_style}</head><body{' class="product-introduction"' if intro else ''}>
<a class="skip" href="#main">跳到正文</a>
<header class="wrap"><a class="brand" href="{prefix}">piano.com.cn <span>软件下载</span></a>{home_nav}</header>
<main class="wrap" id="main">
{crumb}
{nav}{body}</main>
<footer class="wrap"><nav aria-label="页脚"><a href="{prefix}">软件下载首页</a>{('<a href="copyright.html">版权与许可</a>') if slug else ''}</nav><p>piano.com.cn · <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">陕ICP备2026030265号-1</a></p></footer>
</body></html>'''

def platform_links(slug):
    available = [label for _,label,version in PRODUCTS[slug]['platforms'] if version]
    return '<p class="platform-summary"><span>可用平台</span>' + ' / '.join(available) + '</p>'

def root_page():
    entries = ''
    for slug,p in PRODUCTS.items():
        entries += f'''<article class="catalog-entry" aria-labelledby="{slug}-title"><div class="product-heading"><img src="{slug}/{p['icon']}" width="52" height="52" alt=""><h2 id="{slug}-title"><a href="{slug}/">{p['name']}</a></h2></div><p class="description">{p['description']}</p>
{platform_links(slug)}<p class="catalog-actions"><a class="button" href="{slug}/">了解软件</a><a class="text-action" href="{slug}/download.html">版本下载</a></p></article>'''
    write('index.html', shell('软件下载', '选择软件，查看功能介绍、分平台下载、使用安装指南和版权说明。', f'<section class="directory-intro"><h1>软件下载</h1><p class="lead">选择软件，找到适合你的版本。</p></section><section class="catalog-grid" aria-label="软件目录">{entries}</section>'))

def package(title, text, label, url, secondary=False):
    return f'<li><div><h3>{title}</h3><p>{text}</p></div><a class="button{" secondary-button" if secondary else ""}" href="{url}">{label}</a></li>'

def release(slug, key, title, version, requirement, packages, links='', note=''):
    return f'''<article class="platform" id="{key}" aria-labelledby="{key}-title"><div class="platform-heading"><h2 id="{key}-title">{title}</h2><p class="version">{version}</p></div><p class="requirements">{requirement}</p><ul class="packages">{packages}</ul><p class="release-links"><a href="guide.html#{key}">下载安装方法</a>{links}</p>{('<p class="small">'+note+'</p>') if note else ''}</article>'''

def pending(key, label):
    return f'<article class="platform unavailable" id="{key}" aria-labelledby="{key}-title"><div class="platform-heading"><h2 id="{key}-title">{label}</h2><p class="status">暂未提供</p></div></article>'

def epaper_releases():
    win = package('单文件 EXE', '下载后直接运行，无需安装。约 54.4 MB。', '下载 Windows EXE', WIN+'EPaperAssistant-Windows-x64-v0.9.0-rc3.exe')
    win += package('便携版 ZIP', '完整解压后运行，保留整个文件夹。约 54.3 MB。', '下载 Windows ZIP', WIN+'EPaperAssistant-Windows-x64-portable-v0.9.0-rc3.zip', True)
    mac = package('DMG 安装包', '打开后将应用拖入 Applications。约 52.2 MB。', '下载 Mac DMG', MAC+'EPaperAssistant-1.0.2-macOS-arm64.dmg')
    mac += package('ZIP 应用包', '解压后将应用移入 Applications。约 44.6 MB。', '下载 Mac ZIP', MAC+'EPaperAssistant-1.0.2-macOS-arm64.zip', True)
    return release('epaper-assistant','windows','Windows','0.9.0-rc3 · 候选版','x64 · 已在 Windows 11 构建与检查 · 尚未代码签名',win, f'<a href="{GH}/releases/tag/epaper-windows-v0.9.0-rc3">版本说明</a><a href="{WIN}EPaperAssistant-Windows-v0.9.0-rc3-SHA256SUMS.txt">SHA-256 校验</a>', 'Windows 10 和不同 USB 驱动环境仍待验证。') + release('epaper-assistant','mac','Mac','1.0.2 · 预览版','Apple Silicon（arm64）· macOS 26 及以上 · 不适用于 Intel Mac',mac, f'<a href="{GH}/releases/tag/epaper-macos-v1.0.2">版本说明</a><a href="{MAC}EPaperAssistant-macOS-v1.0.2-SHA256SUMS.txt">SHA-256 校验</a>', '临时签名，尚未通过 Apple 公证；其他 Mac 可能受到系统安全检查拦截。请勿关闭系统安全功能。') + ''.join(pending(key,label) for key,label in [('ios','iOS'),('android','安卓'),('harmony','鸿蒙')])

def site_shell(title, description, body, slug=None, active='intro', style=None):
    prefix = '../' if slug else './'
    product_bar = ''
    if slug:
        product = PRODUCTS[slug]
        items = [('intro', './', '产品介绍'), ('downloads', 'download.html', '下载'), ('guide', 'guide.html', '使用指南'), ('copyright', 'copyright.html', '版权与许可')]
        links = ''.join(f'<a href="{url}"' + (' aria-current="page"' if key == active else '') + f'>{label}</a>' for key, url, label in items)
        product_bar = f'''<div class="product-bar"><div class="wrap product-bar-inner">
  <a class="product-brand" href="./"><img src="{product['icon']}" width="28" height="28" alt="">{product['short_name']}</a>
  <nav aria-label="{product['short_name']} 产品导航">{links}</nav>
</div></div>'''
    top_products = ''.join(
        f'<a href="{prefix}{key}/"' + (' aria-current="true"' if key == slug else '') + f'>{PRODUCTS[key]["short_name"]}</a>'
        for key in ('synco', 'epaper-assistant')
    )
    main_class = ' document-content' if active in ('guide', 'copyright') else ''
    page_style = f'<link rel="stylesheet" href="{prefix}assets/{style}">' if style else ''
    return f'''<!doctype html>
<html lang="zh-CN" data-type="software"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(description, quote=True)}"><meta name="page-type" content="software"><meta name="site-kind" content="software">
<title>{escape(title)} · piano.com.cn</title><link rel="stylesheet" href="{prefix}assets/site-v1.css">{page_style}</head><body>
<a class="skip" href="#main">跳到正文</a>
<header class="site-header"><div class="wrap site-header-inner">
  <a class="site-brand" href="{prefix}"><span>piano.com.cn</span><span>软件</span></a>
  <nav aria-label="软件目录导航">{top_products}</nav>
</div></header>
{product_bar}
<main class="wrap{main_class}" id="main">{body}</main>
<footer class="site-footer"><div class="wrap site-footer-inner">
  <a href="{prefix}">piano.com.cn 软件下载</a>
  <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">陕ICP备2026030265号-1</a>
</div></footer>
</body></html>'''

def download_action(label, url, target=None, primary=False, external=False):
    treatment = 'button' if primary else 'button secondary-button'
    target_attribute = f' data-download-target="{target}"' if target else ''
    counter = '<span class="download-count" data-download-count hidden></span>' if target else ''
    arrow = '<span class="icon-arrow icon-external" aria-hidden="true"></span>' if external else ''
    return f'<div class="download-option"><a class="{treatment}" href="{escape(url, quote=True)}"{target_attribute}>{label}{arrow}</a>{counter}</div>'


def download_row(platform, title, details, actions, links=''):
    return f'''<section class="download-row" id="{platform}" aria-labelledby="{platform}-title">
  <div class="download-device"><h2 id="{platform}-title">{title}</h2>{details}{links}</div>
  <div class="download-actions">{actions}</div>
</section>'''


def synco_download_content():
    apk = download_action('下载 APK', 'downloads/Synco-Android-1.3-release.apk', 'android-apk', primary=True)
    vivo = download_action('vivo 应用商店', VIVO, 'vivo', external=True)
    huawei = download_action('华为应用市场', HUAWEI, 'appgallery', external=True) if HUAWEI else '<p class="download-meta">暂未提供</p>'
    apple = download_action('App Store', APPLE, 'app-store', external=True)
    return (
        download_row('android', '安卓', '<p>Android 8.0 及以上</p><p class="download-meta">3.2 MB · 构建 9 · 原发布签名</p>', apk + vivo)
        + download_row('harmony', '鸿蒙', '<p>HarmonyOS 5 及以上 · 手机、折叠屏和平板</p>', huawei)
        + download_row('ios', 'iPhone / iPad', '<p>iOS 17.0 或 iPadOS 17.0 及以上</p>', apple)
    )

def synco_download_page():
    slug = 'synco'
    product = PRODUCTS[slug]
    heading = '下载 Synco'
    content = f'''<section class="synco-download-cards" id="downloads" aria-labelledby="download-title">
  <div class="catalog-intro"><h1 id="download-title">{heading}</h1><p>版本 1.3</p></div>
  <div class="download-platforms">{synco_download_content()}</div>
  <p class="download-support">
    <a href="guide.html">安装与兼容性</a>
    <a href="android-privacy-1.3.html">安卓隐私政策</a>
    <a href="https://synco.piano.com.cn/synco/privacy.html">iOS 隐私政策</a>
  </p>
</section><script src="download-preferences.js" defer></script><script src="download-stats.js" defer></script>'''
    write(f'{slug}/download.html', site_shell(
        heading, product['name'] + '的版本、系统要求和下载地址。', content,
        slug, 'downloads', style='synco-download.css',
    ))

def product_page(slug):
    p = PRODUCTS[slug]
    features = ''.join(f'<div><dt>{title}</dt><dd>{text}</dd></div>' for title,text in p['features'])
    extra = '<p class="small">适配 Sony DPT-RP1 / CP1 与富士通 QUADERNO A4/A5。<a href="guide.html#compatibility">查看兼容性与使用范围</a>。</p>' if slug=='epaper-assistant' else ''
    story = '<section class="section reading"><h2>为什么做这个软件</h2><p>日常使用中，觉得 Sony 官方 Digital Paper App 不够好用，整理大量 PDF 乐谱和文档时不够顺手。因此，希望做一个更贴近电脑文件管理习惯的工具，让传文件、分文件夹和移动资料这些操作更直接。</p></section>' if slug=='epaper-assistant' else ''
    heading = 'Synco <span class="product-subtitle">切分光影节拍器</span>' if slug=='synco' else p['name']
    line = '让节奏，以光影自然流动。' if slug=='synco' else '让电子纸里的文件，井然有序。'
    platforms = 'iOS / iPadOS · 安卓 · 鸿蒙' if slug=='synco' else 'Windows · Mac · USB 有线连接'
    visual = '<div class="phone-visual"><img src="synco-screen.webp" width="540" height="1200" alt="Synco 真实手机界面：80 BPM、节拍调节与蓝色光影提示" fetchpriority="high"></div>' if slug=='synco' else '<div class="desktop-visual"><img src="desktop-screen.webp" width="1360" height="860" alt="电子纸助手 Windows 当前界面，使用隔离演示资料展示目录、文件操作与 PDF 预览" fetchpriority="high"></div>'
    feature_title = '把注意力，留给每一拍。' if slug=='synco' else '让整理，更加顺手。'
    content = f'''<section class="product-hero {'hero-phone' if slug=='synco' else 'hero-desktop'}" aria-labelledby="product-title"><div class="hero-copy"><img class="app-icon" src="{p['icon']}" width="56" height="56" alt=""><h1 id="product-title">{heading}</h1><p class="hero-line">{line}</p><p class="hero-description">{p['description']}</p><div class="actions"><a class="button" href="download.html">下载软件</a><a href="guide.html">使用与安装</a></div><p class="hero-platforms">{platforms}</p></div>{visual}</section>
<section class="section product-features" aria-labelledby="features-title"><h2 id="features-title">{feature_title}</h2><dl class="features">{features}</dl>{extra}</section>
{story}<section class="product-close"><h2>开始使用{p['name'] if slug=='epaper-assistant' else ' Synco'}</h2><a class="button" href="download.html">选择平台与版本</a></section>'''
    write(f'{slug}/index.html',shell(p['name'],p['description'],content,slug))

def download_page(slug):
    if slug == 'synco':
        synco_download_page()
        return

    p=PRODUCTS[slug]
    tabs='<nav class="platform-jump" aria-label="选择平台">'+''.join(f'<a href="#{key}">{label}</a>' for key,label,_ in p['platforms'])+'</nav>'
    content=f'<section class="page-title" id="downloads"><h1>版本下载</h1><p class="lead">{p["name"]}</p><p class="secondary">选择设备平台，下载对应版本。</p>{tabs}</section>'
    content+=epaper_releases()
    write(f'{slug}/download.html',shell(p['name']+'版本下载',p['name']+'的各平台版本、系统要求与安装包下载。',content,slug,'downloads'))

def guide_page(slug):
    name = PRODUCTS[slug]['name']
    if slug=='epaper-assistant':
        sections = '''<section class="section reading" id="windows"><h2>Windows 下载安装</h2><ol><li>在<a href="./#windows">Windows 下载区</a>选择单文件 EXE 或便携 ZIP。</li><li>EXE 下载后直接运行；ZIP 须完整解压，再启动目录中的程序，不要只取出 EXE。</li><li>此版尚未代码签名。若安全软件拦截，请先核对下载来源和 SHA-256；不要关闭系统安全防护。</li></ol></section>
<section class="section reading" id="mac"><h2>Mac 下载安装</h2><ol><li>先确认使用 Apple Silicon 芯片，且系统为 macOS 26 或以上，再从<a href="./#mac">Mac 下载区</a>下载。</li><li>DMG：打开安装包，把“电子纸助手”拖入 Applications。ZIP：解压后把应用移入 Applications。</li><li>从 Applications 启动。当前是临时签名、未公证的预览版；若系统阻止启动，请保留提示并反馈，不要关闭系统安全功能。</li></ol><p>升级时替换应用即可，本机配对资料会保留。</p></section>
<section class="section reading" id="connect"><h2>第一次连接电子纸</h2><ol><li>使用支持数据传输的 USB 线连接设备，保持设备唤醒。</li><li>软件侧栏只显示实际接入的设备；首次连接时输入电子纸屏幕上的验证码。</li><li>连接成功后浏览目录，上传或下载 PDF。不需要安装 Python，也无需在电子纸上安装辅助 APK。</li></ol></section>
<section class="section reading"><h2>整理 PDF 文件</h2><dl class="features"><div><dt>上传与下载</dt><dd>上传 PDF 到当前目录，或将设备文件下载到电脑；上传和下载不会自动覆盖同名文件。</dd></div><div><dt>剪切、复制、粘贴</dt><dd>文件右键菜单可操作；Windows 使用 Ctrl+X/C/V，Mac 使用 Command+X/C/V。剪切后文件名变灰，Esc 取消剪切。</dd></div><div><dt>移动与覆盖</dt><dd>点击“移动”后逐层选择目标文件夹。移动或粘贴遇到同名文件先确认是否覆盖，默认取消；出现异常时刷新源和目标目录核对，不重复点击。</dd></div><div><dt>预览与打开</dt><dd>选中 PDF 自动预览，双击在电脑上打开副本；电脑上的编辑不会自动回传。</dd></div></dl></section>
<section class="section reading" id="compatibility"><h2>兼容性与使用范围</h2><p>适配 Sony DPT-RP1、DPT-CP1 和富士通 QUADERNO A4/A5 系列。Windows 的 RP1、CP1、FMVDP53C 有基本连接与文件操作实测记录；其他型号主要完成识别和协议适配，不代表已逐款实测。</p><p>剪贴板只用于当前设备内的 PDF；文件夹递归移动/复制、跨设备剪贴板、拖出到文件管理器和自动同步尚未开放。新增覆盖流程仍待各型号实机验收。</p><p>覆盖异常时，核对可能保留的“覆盖备份”文件。避免其他客户端同时改动相同文件。</p><p>SHA-256 清单在各平台下载区。Windows 用 PowerShell 的 Get-FileHash，Mac 用 shasum -a 256 核对下载文件。</p></section>
<section class="section reading"><h2>iOS、安卓、鸿蒙</h2><p>这三个平台暂未提供公开下载；安装与使用说明会随正式提供的版本补充。</p></section>'''
    else:
        sections = '''<section class="section reading" id="ios"><h2>iPhone / iPad 下载安装</h2><ol><li>在<a href="./#ios">iOS 下载区</a>打开官方 App Store 页面。</li><li>核对应用名“Synco · 切分光影节拍器”和开发者“瑞 郭”，点击“获取”。</li><li>安装后从主屏幕打开。需要 iOS / iPadOS 17.0 或以上；版本和地区可用性以商店页面显示为准。</li></ol></section>
<section class="section reading" id="android"><h2>安卓下载安装</h2><ol><li>在安卓手机浏览器中从<a href="./#android">安卓下载区</a>下载 1.3 APK。</li><li>在浏览器下载列表中打开 APK，按系统提示安装；如被询问，仅允许当前安装来源完成本次安装。</li><li>安装完成后打开 Synco，阅读并选择是否接受隐私说明。不同平台的安装包不能通用。</li></ol></section>
<section class="section reading" id="harmony"><h2>鸿蒙下载安装</h2><ol><li>在 HarmonyOS 5 或以上的设备中，从<a href="./#harmony">鸿蒙下载区</a>打开华为官方应用页面。</li><li>核对应用名“Synco 切分光影节拍器”和开发者“郭瑞”，在华为应用市场按提示安装。</li><li>安装完成后打开应用。电脑浏览器显示的是应用预览页，请在兼容的鸿蒙设备中完成安装；无需手动安装开发用 HAP。</li></ol></section>
<section class="section reading"><h2>开始节奏练习</h2><ol><li>打开软件后，轻点上方光影区域开始或暂停。</li><li>通过速度控件调整节拍速度，再选择需要的拍数和细分。</li><li>点击拍点设置或取消重音，观察光影与声音同步提示。</li><li>需要时在设置中调整音色、配色和光影样式；完整设置可通过免费邀请码解锁。</li><li>练习结束后点暂停；后台和锁屏行为以所用平台的当前版本为准。</li></ol></section>
<section class="section reading"><h2>邀请码与离线使用</h2><p>首页基础节拍无需邀请码即可离线使用。邀请码免费，不要求付费、评分或转发。</p><p>iOS 使用 iCloud 账号恢复资格；安卓、鸿蒙使用其应用内的匿名邀请和恢复方式，换机或重装前请保存恢复码。不同平台的资格不要当作互通，请阅读当前平台的恢复提示。</p><p>如果遇到问题，请记录设备型号、系统版本和现象，联系 <a href="mailto:guorui@piano.com.cn">guorui@piano.com.cn</a>；不要发送账号密码或验证码。</p></section>'''
    sections = sections.replace('href="./#', 'href="download.html#')
    write(f'{slug}/guide.html',shell(name+'使用与安装',name+'的下载安装方法、首次使用步骤及常用操作。',f'<section class="page-title"><h1>使用与安装</h1><p class="lead">{name}</p></section>'+sections,slug,'guide'))

def copyright_page(slug):
    name=PRODUCTS[slug]['name']
    if slug=='epaper-assistant':
        text=f'''<section class="section reading"><h2>软件与公开下载</h2><p>本网站提供电子纸助手的安装包和使用说明。公开下载不表示私有应用源码已经开源。Sony、Digital Paper、QUADERNO 等名称用于说明兼容设备，其商标归相应权利人所有。</p><p>第三方组件的版权和许可证继续适用，公开下载不改变这些组件原有的许可权利。</p></section>
<section class="section reading"><h2>第三方组件与许可文件</h2><p>Windows 0.9.0-rc3 使用 Qt / PySide6 / Shiboken6、dpt-rp1-py、pySerial、Python 等组件。按对应 LGPL、MIT、BSD、PSF 等许可证分发，完整清单和许可全文见各版本的许可包。</p><ul><li><a href="{WIN}EPaperAssistant-ThirdPartyNotices-v0.9.0-rc3.zip">Windows 0.9.0-rc3 第三方许可 ZIP</a></li><li><a href="{MAC}EPaperAssistant-macOS-v1.0.2-ThirdPartyNotices.zip">Mac 1.0.2 第三方许可 ZIP</a></li><li><a href="#components">组件版本、对应上游源码与许可说明</a></li></ul><p>Mac 的实际依赖清单和许可同时包含在应用 Contents/Resources/licenses 中。不同平台的依赖版本可能不同，请查阅对应发布包。</p></section>
<section class="section reading" id="components"><h2>组件版本、源码与许可</h2><p>以下版本对应 Windows 0.9.0-rc3；Mac 1.0.2 请参阅上方 Mac 许可包和应用内清单。本说明可直接在本站阅读，上游源码仍由相应项目提供。</p>
<h3>Qt / PySide6 / Shiboken6 6.12.0</h3><p>Windows 版采用 LGPLv3 选项，动态链接未修改的原版共享库。允许为调试这些库的修改而进行必要的逆向工程。许可全文随第三方许可 ZIP 提供；其中上游附带的商业许可是另一许可选项，不表示使用者必须购买商业许可。</p>
<ul><li><a href="https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-6.12.0-src/">PySide6 / Shiboken6 6.12.0 对应源码</a></li><li><a href="https://download.qt.io/official_releases/qt/6.12/6.12.0/single/">Qt 6.12.0 完整源码</a></li><li><a href="https://download.qt.io/official_releases/qt/6.12/6.12.0/submodules/">Qt 6.12.0 分模块源码</a></li><li><a href="https://doc.qt.io/qtforpython-6/licenses.html">Qt for Python 许可说明</a></li></ul>
<h3>替换共享库</h3><p>如需使用修改过且接口兼容的 Qt/PySide6 共享库，请使用便携版：先退出程序并备份解压目录，再用兼容构建替换 <code>_internal/PySide6</code>、<code>_internal/shiboken6</code> 中对应 DLL/PYD，保持插件和依赖一致后启动。不要在程序运行时替换。本应用不限制上述用途；单文件版会临时解包运行库，便携版更适合替换和调试。</p>
<h3>其他组件</h3><ul><li>dpt-rp1-py 0.1.21 · MIT：<a href="https://github.com/janten/dpt-rp1-py/tree/9619cd0c5151ca791ec98f8049c7afe9ef70bfa3">对应上游源码</a>。</li><li>pySerial 3.5 · BSD：<a href="https://github.com/pyserial/pyserial/tree/v3.5">上游源码及许可</a>。</li><li>Python 3.12.10 · PSF：<a href="https://www.python.org/downloads/release/python-31210/">对应版本及源码</a>。</li><li>PyInstaller 引导程序依其上游许可和引导程序例外分发。Requests、urllib3、certifi、idna、字符编码、加密及其他依赖的许可全文见第三方许可 ZIP 和组件清单。</li></ul><p>组件清单包含运行和构建依赖，不含设备文件、用户资料或凭据。</p></section>'''
    else:
        text='''<section class="section reading"><h2>作者与版权</h2><p>© 2026 郭瑞。Synco · 切分光影节拍器，作者：郭瑞（西安音乐学院）。</p><p>联系：<a href="mailto:guorui@piano.com.cn">guorui@piano.com.cn</a>。软件可从本网站或对应官方应用商店下载；提供下载不表示应用源码已开源。</p><p>软件使用的第三方组件仍遵循各自的版权和许可证；App Store、华为应用市场及平台名称的权利归相应权利人所有。</p></section>
<section class="section reading"><h2>免费使用与邀请码</h2><p>首页基础节拍可免费使用，完整设置通过免费邀请码解锁。邀请码不出售，不以付费、评分或转发为条件。</p></section>
<section class="section reading"><h2>隐私与备案</h2><ul><li><a href="https://synco.piano.com.cn/synco/privacy.html">iOS 隐私政策</a></li><li><a href="android-privacy-1.3.html">安卓 1.3 隐私政策</a></li></ul><p>App 备案号：陕ICP备2026030265号-2A。网站备案号：陕ICP备2026030265号-1。</p></section>'''
    write(f'{slug}/copyright.html',shell(name+'版权说明',name+'的作者、版权与第三方许可说明。',f'<section class="page-title"><h1>版权与许可</h1><p class="lead">{name}</p></section>'+text,slug,'copyright'))

root_page()
for slug in PRODUCTS:
    product_page(slug)
    download_page(slug)
    guide_page(slug)
    copyright_page(slug)
print('Built catalog and two products: introductions, platform downloads, guides, copyright pages.')
