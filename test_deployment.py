#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
部署测试脚本
用于验证前端构建和部署是否成功
"""

import os
import sys
import requests
import time

def check_frontend_build():
    """检查前端构建文件是否存在"""
    print("检查前端构建文件...")
    
    required_files = [
        'backend/web/index.html',
        'backend/web/assets/',
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ 缺少以下文件: {missing_files}")
        return False
    else:
        print("✅ 前端构建文件检查通过")
        return True

def check_backend_dependencies():
    """检查后端依赖"""
    print("检查后端依赖...")
    
    try:
        import flask
        import flask_cors
        print("✅ 后端依赖检查通过")
        return True
    except ImportError as e:
        print(f"❌ 后端依赖缺失: {e}")
        return False

def test_backend_api():
    """测试后端API是否正常"""
    print("测试后端API...")
    
    try:
        # 启动后端服务（如果未运行）
        import subprocess
        import threading
        
        # 检查后端是否已经在运行
        try:
            response = requests.get('http://localhost:5000/api/accounts', timeout=5)
            if response.status_code == 200:
                print("✅ 后端API测试通过")
                return True
        except requests.exceptions.RequestException:
            pass
        
        # 如果后端未运行，尝试启动
        print("后端服务未运行，尝试启动...")
        
        def start_backend():
            subprocess.run([sys.executable, 'backend/app.py'], 
                         cwd=os.getcwd(), 
                         capture_output=True)
        
        backend_thread = threading.Thread(target=start_backend, daemon=True)
        backend_thread.start()
        
        # 等待后端启动
        time.sleep(3)
        
        # 测试API
        response = requests.get('http://localhost:5000/api/accounts', timeout=10)
        if response.status_code == 200:
            print("✅ 后端API测试通过")
            return True
        else:
            print(f"❌ 后端API返回状态码: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 后端API测试失败: {e}")
        return False

def test_frontend_access():
    """测试前端页面是否可以访问"""
    print("测试前端页面访问...")
    
    try:
        response = requests.get('http://localhost:5000/', timeout=10)
        if response.status_code == 200 and 'index.html' in response.text:
            print("✅ 前端页面访问测试通过")
            return True
        else:
            print(f"❌ 前端页面返回状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 前端页面访问测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("=" * 50)
    print("部署测试开始")
    print("=" * 50)
    
    tests = [
        ("前端构建文件检查", check_frontend_build),
        ("后端依赖检查", check_backend_dependencies),
        ("后端API测试", test_backend_api),
        ("前端页面访问测试", test_frontend_access),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ 测试异常: {e}")
    
    print("\n" + "=" * 50)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！系统部署成功！")
        print("访问地址: http://localhost:5000")
    else:
        print("⚠️  部分测试失败，请检查部署配置")
    
    print("=" * 50)

if __name__ == "__main__":
    main() 