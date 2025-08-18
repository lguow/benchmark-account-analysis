from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from database import Database
from crawler import Crawler
from ai_analyzer import AIAnalyzer
import os

load_dotenv() # 加载环境变量

app = Flask(__name__, static_folder='web', static_url_path='')
CORS(app)

db = Database() # 数据库实例
crawler = Crawler() # 爬虫实例
ai_analyzer = AIAnalyzer() # AI分析器实例
# utils = Utils() # 工具类实例
# logger = Logger() # 日志类实例



@app.route('/api/accounts', methods=['GET'])
# 查询对标账号列表，支持多条件筛选
# 返回JSON格式的账号数据或错误信息
def get_accounts():
    try:
        platform = request.args.get('platform')
        nickname = request.args.get('nickname')
        min_followers = request.args.get('min_followers')
        update_frequency = request.args.get('update_frequency')
        collect_date = request.args.get('collect_date')
        
        accounts = db.get_accounts(platform, nickname, min_followers, update_frequency, collect_date)
        return jsonify({'success': True, 'data': accounts})
    except Exception as e:
        app.logger.error(f"Error in get_accounts: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/accounts', methods=['POST'])
# 新增对标账号，接收平台和主页链接，支持自动采集
# 返回新增账号ID或错误信息
def add_account():
    try:
        data = request.json
        platform = data.get('platform')
        homepage_url = data.get('homepage_url')
        
        if not platform or not homepage_url:
            return jsonify({'success': False, 'error': '平台类型和主页链接不能为空'}), 400
        
        id = db.add_account(platform, homepage_url)
        
        # 如果请求包含自动采集，则执行采集
        if data.get('auto_collect', False):
            crawler.collect_account_data(id,app.logger)
        return jsonify({'success': True, 'data': {'id': id}})
    except Exception as e:
        app.logger.error(f"Error in add_account: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/accounts/<int:id>', methods=['GET'])
# 查询单个对标账号信息，返回详细数据或错误
def get_account(id):
    try:
        account = db.get_account(id)
        app.logger.info(f"get_account: {account}")
        if not account:
            return jsonify({'success': False, 'error': '账号不存在'}), 404
        
        return jsonify({'success': True, 'data': account})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/accounts/<int:account_id>', methods=['PUT'])
# 编辑对标账号信息，支持部分字段更新
# 返回操作成功或错误信息
def update_account(account_id):
    try:
        data = request.json
        db.update_account(account_id, data)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/accounts/<int:id>', methods=['DELETE'])
# 删除对标账号及其关联内容
# 返回操作成功或错误信息
def delete_account(id):
    try:
        db.delete_account(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/accounts/<int:id>/contents', methods=['GET'])
# 查询指定账号的内容详情列表
# 返回内容数据或错误信息
def get_account_contents(id):
    try:
        contents = db.get_account_contents(id)
        return jsonify({'success': True, 'data': contents})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/collectAccount/<int:id>', methods=['POST'])
# 手动触发指定账号的数据采集
# 返回操作成功或错误信息
def collect_account_data(id):
    try:
        result = crawler.collect_account_data(id,app.logger)
        if result is None:
             return jsonify({'success': True}), 200
        if(result.get('code') == 401):
            return jsonify({'success': False, 'error': result.get('msg','')}), 401
        if(result.get('code') == 500):
            return jsonify({'success': False, 'error': result.get('msg','')}), 500
        if(result.get('code') == 200):
            return jsonify({'success': True})
    except Exception as e:
        app.logger.error(f"Error in collect_account_data: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

#collectContent
@app.route('/api/collectContent/<int:content_id>', methods=['POST'])
# 手动触发指定内容的采集
# 返回操作成功或错误信息
def collect_content_data(content_id):
    try:
        crawler.collect_content_data(content_id,app.logger)
        return jsonify({'success': True})
    except Exception as e:
        app.logger.error(f"Error in collect_content_data: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analyze/<int:id>', methods=['POST'])
# 使用AI分析指定内容
# 返回操作成功或错误信息
def analyze_content(id):
    try:
        ai_analyzer.analyze_content(id,app.logger)
        return jsonify({'success': True})
    except Exception as e:
        app.logger.error(f"Error in analyze_content: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/contents/<int:id>', methods=['DELETE'])
# 删除指定内容
# 返回操作成功或错误信息
def delete_content(id):
    try:
        db.delete_content(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/contents/batch', methods=['DELETE'])
# 批量删除指定内容
# 返回操作成功或错误信息
def batch_delete_content():
    try:
        data = request.json
        ids = data.get('ids')
        if not ids:
            return jsonify({'success': False, 'error': 'ids不能为空'}), 400
        db.batch_delete_content(ids)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# 处理前端路由，确保SPA应用正常工作
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    if path and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)