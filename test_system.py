#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统测试脚本
"""

import requests
import json
import time
import sys

def test_backend_api():
    """测试后端API"""
    print("=" * 50)
    print("测试后端API")
    print("=" * 50)
    
    base_url = "http://localhost:5000/api"
    
    try:
        # 测试获取账号列表
        print("1. 测试获取账号列表...")
        response = requests.get(f"{base_url}/accounts")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✓ 获取账号列表成功")
                print(f"   账号数量: {len(data.get('data', []))}")
            else:
                print("✗ 获取账号列表失败")
                print(f"   错误: {data.get('error')}")
        else:
            print(f"✗ 请求失败，状态码: {response.status_code}")
        
        # 测试添加账号
        print("\n2. 测试添加账号...")
        test_account = {
            "platform": "抖音",
            "homepage_url": "https://www.douyin.com/user/test123"
        }
        response = requests.post(f"{base_url}/accounts", json=test_account)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✓ 添加账号成功")
                account_id = data.get('data', {}).get('id')
                print(f"   账号ID: {account_id}")
            else:
                print("✗ 添加账号失败")
                print(f"   错误: {data.get('error')}")
        else:
            print(f"✗ 请求失败，状态码: {response.status_code}")
        
        print("\n✓ 后端API测试完成")
        return True
        
    except requests.exceptions.ConnectionError:
        print("✗ 无法连接到后端服务")
        print("请确保后端服务正在运行: python backend/app.py")
        return False
    except Exception as e:
        print(f"✗ 测试过程中出现错误: {e}")
        return False

def test_frontend():
    """测试前端服务"""
    print("\n" + "=" * 50)
    print("测试前端服务")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:3000")
        if response.status_code == 200:
            print("✓ 前端服务正常运行")
            print("   访问地址: http://localhost:3000")
            return True
        else:
            print(f"✗ 前端服务异常，状态码: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ 无法连接到前端服务")
        print("请确保前端服务正在运行: npm run dev")
        return False
    except Exception as e:
        print(f"✗ 测试过程中出现错误: {e}")
        return False

def test_database():
    """测试数据库连接"""
    print("\n" + "=" * 50)
    print("测试数据库连接")
    print("=" * 50)
    
    try:
        import pymysql
        from backend.config import Config
        
        connection = pymysql.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM benchmark_accounts")
            account_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM content_details")
            content_count = cursor.fetchone()[0]
        
        connection.close()
        
        print("✓ 数据库连接成功")
        print(f"   账号数量: {account_count}")
        print(f"   内容数量: {content_count}")
        return True
        
    except Exception as e:
        print(f"✗ 数据库连接失败: {e}")
        print("请检查:")
        print("1. MySQL服务是否正在运行")
        print("2. 数据库配置是否正确")
        print("3. 是否已运行数据库初始化脚本")
        return False

def test_browser_driver():
    """测试浏览器驱动"""
    print("\n" + "=" * 50)
    print("测试浏览器驱动")
    print("=" * 50)
    
    try:
        from selenium import webdriver
        from selenium.webdriver.firefox.options import Options
        
        options = Options()
        options.add_argument('--headless')
        
        driver = webdriver.Firefox(options=options)
        driver.get("https://www.baidu.com")
        title = driver.title
        driver.quit()
        
        print("✓ Firefox驱动正常工作")
        print(f"   测试页面标题: {title}")
        return True
        
    except Exception as e:
        print(f"✗ Firefox驱动测试失败: {e}")
        print("请检查:")
        print("1. Firefox是否已安装")
        print("2. geckodriver是否在正确位置")
        print("3. Firefox版本是否兼容")
        return False

def main():
    """主测试函数"""
    print("对标账号数据分析系统 - 系统测试")
    print("=" * 50)
    
    tests = [
        ("数据库连接", test_database),
        ("浏览器驱动", test_browser_driver),
        ("后端API", test_backend_api),
        ("前端服务", test_frontend)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ {test_name}测试出现异常: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 50)
    print("测试结果汇总")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总计: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！系统可以正常使用。")
        print("请访问: http://localhost:3000")
    else:
        print(f"\n⚠️  有 {total - passed} 项测试失败，请检查相关配置。")
        print("请参考 README.md 中的故障排除部分。")

if __name__ == "__main__":
    main() 