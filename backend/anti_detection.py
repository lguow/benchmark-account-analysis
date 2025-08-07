# 浏览器高级反检测技巧（Firefox 专版）
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
import random
import os
# import base64

# 获取最新 Firefox 用户代理
latest_user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 12.5; rv:102.0) Gecko/20100101 Firefox/102.0"
]

def stealth_firefox():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(current_dir, 'geckodriver-v0.36.0-win64', 'geckodriver.exe')
    service = Service(executable_path=path)
    # 配置 Firefox 选项
    firefox_options = Options()
    
    # 启用无头模式（可选）
    # firefox_options.add_argument("--headless")
    
    # 禁用自动化特征
    firefox_options.set_preference("dom.webdriver.enabled", False)
    firefox_options.set_preference('useAutomationExtension', False)
    firefox_options.set_preference('dom.navigator.webdriver', False)
    firefox_options.set_preference('dom.navigator.platform', 'Win32')
    firefox_options.set_preference('general.appname.override', 'Netscape')
    firefox_options.set_preference('general.appversion.override', '5.0 (Windows)')
    
    # 设置常见用户偏好
    firefox_options.set_preference("intl.accept_languages", "zh-CN, zh, en-US, en")

    # 随机选择用户代理
    firefox_options.set_preference("general.useragent.override", random.choice(latest_user_agents))
   
    # 初始化 WebDriver
    driver = webdriver.Firefox(service=service, options=firefox_options)
    
    # 核心：通过 execute_script 注入反检测脚本
    stealth_script = """
    // 核心反检测脚本
    Object.defineProperty(navigator, 'webdriver', {
        get: () => undefined,
        configurable: true
    });
    
    // 删除 WebDriver 相关全局变量
    delete window.__webdriverFunc;
    delete window._phantom;
    delete window.callPhantom;
    delete window.phantom;
    
    // 覆盖插件属性
    Object.defineProperty(navigator, 'plugins', {
        get: () => [{
            name: 'Chrome PDF Viewer',
            filename: 'internal-pdf-viewer',
            description: 'Portable Document Format',
            version: '1',
            length: 1
        }],
        configurable: true
    });
    
    // 覆盖 mimeTypes 属性
    Object.defineProperty(navigator, 'mimeTypes', {
        get: () => [{
            type: 'application/pdf',
            suffixes: 'pdf',
            description: '',
            enabledPlugin: {
                name: 'Chrome PDF Viewer',
                filename: 'internal-pdf-viewer',
                description: 'Portable Document Format',
                version: '1',
                length: 1
            }
        }],
        configurable: true
    });
    
    // 覆盖语言属性
    Object.defineProperty(navigator, 'languages', {
        get: () => ['zh-CN', 'zh', 'en'],
        configurable: true
    });
    
    // 覆盖 permissions 属性
    const originalQuery = window.navigator.permissions.query;
    window.navigator.permissions.query = (parameters) => (
        parameters.name === 'notifications' ? 
            Promise.resolve({ state: Notification.permission }) :
            originalQuery(parameters)
    );
    
    // 覆盖 console.debug 方法
    console.debug = () => {};
    
    // 添加额外防护
    window.navigator.chrome = undefined;
    window.navigator.brave = undefined;

    // 处理 WebGL 指纹
    const getParameter = WebGLRenderingContext.prototype.getParameter;
    WebGLRenderingContext.prototype.getParameter = function(parameter) {
        if (parameter === 37445) { // UNMASKED_VENDOR_WEBGL
            return "Intel Inc.";
        }
        if (parameter === 37446) { // UNMASKED_RENDERER_WEBGL
            return "Intel Iris OpenGL Engine";
        }
        return getParameter.apply(this, arguments);
    };
    // 覆盖 getParameter 方法
    WebGLRenderingContext.prototype.getParameter = function(parameter) {
        if (parameter === 37445) { // UNMASKED_VENDOR_WEBGL
            return "Intel Inc.";
        }
        if (parameter === 37446) { // UNMASKED_RENDERER_WEBGL
            return "Intel Iris OpenGL Engine";
        }
        return getParameter.apply(this, arguments);
    };

    """
    
    # 在每次页面加载前执行脚本
    driver.execute_script(f"""
    // 确保在页面加载前执行
    if (document.readyState === 'loading') {{
        document.addEventListener('DOMContentLoaded', function() {{
            {stealth_script}
        }});
    }} else {{
        {stealth_script}
    }}
    window.__originalOpen = window.open;
    window.open = function() {{
        const newWindow = __originalOpen.apply(this, arguments);
        if (newWindow) {{
            newWindow.eval(`{stealth_script}`);
        }}
        return newWindow;
    }};
    {stealth_script}
    """)
    
    return driver

# 每次导航后重新注入脚本
def inject_after_navigation(driver):
    driver.execute_script(stealth_script)

# driver.get("https://example.com")
# inject_after_navigation(driver)

# 使用示例
# if __name__ == "__main__":
#     driver = stealth_firefox()
    
#     try:
#         # 测试网站
#         driver.get("https://bot.sannysoft.com/")
#         print("访问测试网站，请检查浏览器特征...")
        
#         # 验证注入效果
#         driver.execute_script("""
#             console.log('Webdriver 检测结果:', navigator.webdriver);
#             console.log('插件数量:', navigator.plugins.length);
#             alert('检查完成！请查看控制台输出');
#         """)
        
#         input("按 Enter 键继续访问目标网站...")
        
#         # 访问目标网站
#         driver.get("https://www.example.com")
#         print("成功访问目标网站!")
        
#     finally:
#         driver.quit()