from playwright.sync_api import sync_playwright
import time

# WebVPN主页
vpn_url = "https://webvpn.cdtu.edu.cn/"
# =========这里改成【WebVPN里面教务系统的完整链接】（在Chrome复制地址栏）=========
edu_url = "https://webvpn.cdtu.edu.cn/你的教务代理地址"
interval = 2

with sync_playwright() as p:
    # 连接PowerShell启动的Chrome
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    context = browser.contexts[0]
    page = context.new_page()

    print("第一步：访问WebVPN主页...")
    # 先打开webvpn（你已经手动登录过，cookie保留）
    page.goto(vpn_url, timeout=8000, wait_until="networkidle")
    print("WebVPN首页加载完成，准备访问教务系统")
    time.sleep(1)

    print("开始尝试访问教务系统...")
    while True:
        try:
            # 访问教务系统页面
            page.goto(edu_url, timeout=8000, wait_until="networkidle")
            title = page.title()
            print(f"✅ 教务系统加载成功，页面标题：{title}")
            input("教务系统进去了，按回车结束")
            break
        except Exception as e:
            print(f"❌ 教务系统访问失败：{e}")
        time.sleep(interval)

    browser.close()
#