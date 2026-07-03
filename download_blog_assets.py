import cloudscraper, os
scraper = cloudscraper.create_scraper()
base = r'C:\Users\Admin\Desktop\Trading site\Qoutex\static'
urls = {
    'https://blog.qxbroker.com/wp-content/themes/qxbroker/build/index.css?ver=6.9': os.path.join(base, 'css', 'blog-index.css'),
    'https://blog.qxbroker.com/wp-content/themes/qxbroker/src/scripts/simple-likes-public.js?ver=0.5': os.path.join(base, 'js', 'simple-likes-public.js'),
    'https://blog.qxbroker.com/wp-content/uploads/2024/05/desktop-Logo.svg': os.path.join(base, 'img', 'desktop-Logo.svg'),
    'https://blog.qxbroker.com/wp-content/uploads/2024/05/mobile-Logo.svg': os.path.join(base, 'img', 'mobile-Logo.svg'),
    'https://blog.qxbroker.com/wp-content/uploads/2024/06/sidebar-img-min.webp': os.path.join(base, 'img', 'sidebar-img-min.webp'),
    'https://blog.qxbroker.com/wp-content/uploads/2024/06/placeholder-18x18.webp': os.path.join(base, 'img', 'placeholder-18x18.webp'),
}
for url, dest in urls.items():
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        r = scraper.get(url, timeout=30)
        if r.status_code == 200:
            with open(dest, 'wb') as f:
                f.write(r.content)
            print('OK: ' + url.split('?')[0].split('/')[-1])
        else:
            print('FAIL ' + str(r.status_code) + ': ' + url.split('?')[0].split('/')[-1])
    except Exception as e:
        print('ERROR: ' + str(e))
print('Done')
