from flask import Flask, render_template, jsonify, request, session
import os
import subprocess
import plistlib
import shutil
from pathlib import Path
import json
import sqlite3
from datetime import datetime, timedelta
from urllib.parse import urlparse
import glob
import base64
from cryptography.fernet import Fernet
import hashlib

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Session için secret key

# Şifre saklama için basit encryption
class PasswordManager:
    def __init__(self):
        self.config_file = os.path.expanduser('~/.uninstaller_config.enc')
        self.key_file = os.path.expanduser('~/.uninstaller_key')
        self._ensure_key()
    
    def _ensure_key(self):
        """Encryption key oluştur veya yükle"""
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
            os.chmod(self.key_file, 0o600)  # Sadece kullanıcı okuyabilsin
        
        with open(self.key_file, 'rb') as f:
            self.key = f.read()
        
        self.cipher = Fernet(self.key)
    
    def save_password(self, password):
        """Şifreyi şifreleyerek kaydet"""
        encrypted = self.cipher.encrypt(password.encode())
        with open(self.config_file, 'wb') as f:
            f.write(encrypted)
        os.chmod(self.config_file, 0o600)
        return True
    
    def get_password(self):
        """Kaydedilmiş şifreyi al"""
        if not os.path.exists(self.config_file):
            return None
        
        try:
            with open(self.config_file, 'rb') as f:
                encrypted = f.read()
            decrypted = self.cipher.decrypt(encrypted)
            return decrypted.decode()
        except:
            return None
    
    def delete_password(self):
        """Kaydedilmiş şifreyi sil"""
        if os.path.exists(self.config_file):
            os.remove(self.config_file)
        return True
    
    def has_password(self):
        """Şifre kaydedilmiş mi?"""
        return os.path.exists(self.config_file)

password_manager = PasswordManager()

class MacAppManager:
    """macOS uygulamalarını yönetmek için sınıf"""
    
    def __init__(self):
        self.app_locations = [
            '/Applications',
            os.path.expanduser('~/Applications'),
            '/System/Applications',
            '/System/Library/CoreServices'
        ]
        
    def get_all_apps(self):
        """Tüm yüklü uygulamaları listele"""
        apps = []
        seen_names = set()
        
        for location in self.app_locations:
            if not os.path.exists(location):
                continue
                
            try:
                for item in os.listdir(location):
                    if item.endswith('.app'):
                        app_path = os.path.join(location, item)
                        app_name = item[:-4]  # .app uzantısını kaldır
                        
                        if app_name in seen_names:
                            continue
                        seen_names.add(app_name)
                        
                        # Uygulama bilgilerini al
                        app_info = self.get_app_info(app_path, app_name)
                        apps.append(app_info)
            except PermissionError:
                continue
        
        return sorted(apps, key=lambda x: x['name'].lower())
    
    def get_app_info(self, app_path, app_name):
        """Uygulama detaylı bilgilerini al"""
        info = {
            'name': app_name,
            'path': app_path,
            'size': self.get_directory_size(app_path),
            'version': 'Unknown',
            'bundle_id': None
        }
        
        # Info.plist dosyasından bilgi al
        plist_path = os.path.join(app_path, 'Contents', 'Info.plist')
        if os.path.exists(plist_path):
            try:
                with open(plist_path, 'rb') as f:
                    plist_data = plistlib.load(f)
                    info['version'] = plist_data.get('CFBundleShortVersionString', 'Unknown')
                    info['bundle_id'] = plist_data.get('CFBundleIdentifier', None)
            except:
                pass
        
        return info
    
    def get_directory_size(self, path):
        """Dizin boyutunu hesapla"""
        total = 0
        try:
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total += os.path.getsize(filepath)
                    except:
                        pass
        except:
            pass
        return self.format_size(total)
    
    def format_size(self, bytes):
        """Byte'ları okunabilir formata çevir"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes < 1024.0:
                return f"{bytes:.2f} {unit}"
            bytes /= 1024.0
        return f"{bytes:.2f} TB"
    
    def find_app_related_files(self, app_name, bundle_id):
        """Uygulamayla ilişkili TÜM dosyaları bul"""
        related_files = []
        
        search_locations = [
            os.path.expanduser('~/Library/Application Support'),
            os.path.expanduser('~/Library/Caches'),
            os.path.expanduser('~/Library/Preferences'),
            os.path.expanduser('~/Library/Logs'),
            os.path.expanduser('~/Library/Cookies'),
            os.path.expanduser('~/Library/WebKit'),
            os.path.expanduser('~/Library/Saved Application State'),
            os.path.expanduser('~/Library/Containers'),
            os.path.expanduser('~/Library/Group Containers'),
            '/Library/Application Support',
            '/Library/Caches',
            '/Library/Preferences',
            '/Library/Logs',
            '/Library/LaunchAgents',
            '/Library/LaunchDaemons',
            '/Library/PrivilegedHelperTools',
            os.path.expanduser('~/Library/LaunchAgents'),
        ]
        
        search_terms = [app_name.lower()]
        if bundle_id:
            search_terms.append(bundle_id.lower())
        
        for location in search_locations:
            if not os.path.exists(location):
                continue
                
            try:
                for item in os.listdir(location):
                    item_lower = item.lower()
                    for term in search_terms:
                        if term in item_lower:
                            full_path = os.path.join(location, item)
                            size = self.get_directory_size(full_path) if os.path.isdir(full_path) else self.format_size(os.path.getsize(full_path))
                            related_files.append({
                                'path': full_path,
                                'type': 'Directory' if os.path.isdir(full_path) else 'File',
                                'size': size
                            })
                            break
            except PermissionError:
                continue
        
        # plist dosyalarını ara
        pref_locations = [
            os.path.expanduser('~/Library/Preferences'),
            '/Library/Preferences'
        ]
        
        for location in pref_locations:
            if not os.path.exists(location):
                continue
            try:
                for item in os.listdir(location):
                    if item.endswith('.plist'):
                        item_lower = item.lower()
                        for term in search_terms:
                            if term in item_lower:
                                full_path = os.path.join(location, item)
                                related_files.append({
                                    'path': full_path,
                                    'type': 'Plist',
                                    'size': self.format_size(os.path.getsize(full_path))
                                })
                                break
            except:
                continue
        
        return related_files
    
    def uninstall_app(self, app_path, app_name, bundle_id, password):
        """Uygulamayı ve tüm ilişkili dosyaları SİL"""
        deleted_items = []
        errors = []
        
        try:
            # Önce ilişkili dosyaları bul
            related_files = self.find_app_related_files(app_name, bundle_id)
            
            # İlişkili dosyaları sil
            for file_info in related_files:
                try:
                    path = file_info['path']
                    if os.path.isdir(path):
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode != 0:
                            errors.append(f"Error deleting {path}: {result.stderr}")
                        else:
                            deleted_items.append(path)
                    else:
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-f', path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode != 0:
                            errors.append(f"Error deleting {path}: {result.stderr}")
                        else:
                            deleted_items.append(path)
                except Exception as e:
                    errors.append(f"Error deleting {path}: {str(e)}")
            
            # Ana uygulamayı sil
            try:
                result = subprocess.run(
                    ['sudo', '-S', 'rm', '-rf', app_path],
                    input=f"{password}\n",
                    text=True,
                    capture_output=True
                )
                if result.returncode != 0:
                    errors.append(f"Error deleting main app {app_path}: {result.stderr}")
                else:
                    deleted_items.append(app_path)
            except Exception as e:
                errors.append(f"Error deleting main app {app_path}: {str(e)}")
            
            # Launch agents/daemons'ları kaldır
            if bundle_id:
                try:
                    subprocess.run(
                        ['sudo', '-S', 'launchctl', 'remove', bundle_id],
                        input=f"{password}\n",
                        text=True,
                        stderr=subprocess.DEVNULL,
                        check=False
                    )
                except:
                    pass
            
            return {
                'success': len(errors) == 0,
                'deleted_items': deleted_items,
                'errors': errors,
                'total_deleted': len(deleted_items)
            }
            
        except Exception as e:
            return {
                'success': False,
                'deleted_items': deleted_items,
                'errors': [str(e)],
                'total_deleted': len(deleted_items)
            }

# Flask Routes
manager = MacAppManager()

@app.route('/')
def index():
    """Ana sayfa"""
    return render_template('index.html')

@app.route('/api/apps')
def get_apps():
    """Tüm uygulamaları JSON olarak döndür"""
    apps = manager.get_all_apps()
    return jsonify({'apps': apps, 'total': len(apps)})

@app.route('/api/app/details', methods=['POST'])
def get_app_details():
    """Uygulama detaylarını ve ilişkili dosyaları getir"""
    data = request.json
    app_name = data.get('name')
    bundle_id = data.get('bundle_id')
    
    related_files = manager.find_app_related_files(app_name, bundle_id)
    
    return jsonify({
        'app_name': app_name,
        'related_files': related_files,
        'total_files': len(related_files)
    })

@app.route('/api/app/uninstall', methods=['POST'])
def uninstall_app():
    """Uygulamayı tamamen kaldır"""
    data = request.json
    app_path = data.get('path')
    app_name = data.get('name')
    bundle_id = data.get('bundle_id')
    password = data.get('password')
    
    # Önce kaydedilmiş şifreyi kontrol et
    if not password:
        password = password_manager.get_password()
    
    if not password:
        return jsonify({
            'success': False,
            'errors': ['Şifre gerekli! Lütfen ayarlardan şifrenizi kaydedin.'],
            'deleted_items': [],
            'total_deleted': 0
        }), 400
    
    result = manager.uninstall_app(app_path, app_name, bundle_id, password)
    return jsonify(result)

@app.route('/api/browser/history')
def get_browser_history():
    """Tüm tarayıcı geçmişini getir"""
    sites = browser_cleaner.get_all_browsing_history()
    return jsonify({'sites': sites, 'total': len(sites)})

@app.route('/api/browser/cleanup', methods=['POST'])
def cleanup_browser_data():
    """Site verilerini tarayıcılardan temizle"""
    data = request.json
    domain = data.get('domain')
    browsers = data.get('browsers', [])
    password = data.get('password')
    
    # Önce kaydedilmiş şifreyi kontrol et
    if not password:
        password = password_manager.get_password()
    
    if not password:
        return jsonify({
            'success': False,
            'errors': ['Şifre gerekli! Lütfen ayarlardan şifrenizi kaydedin.'],
            'deleted_items': [],
            'total_deleted': 0
        }), 400
    
    if not domain or not browsers:
        return jsonify({
            'success': False,
            'errors': ['Domain ve tarayıcı bilgisi gerekli!'],
            'deleted_items': [],
            'total_deleted': 0
        }), 400
    
    result = browser_cleaner.cleanup_site_data(domain, browsers, password)
    return jsonify(result)

@app.route('/api/settings/password', methods=['GET', 'POST', 'DELETE'])
def manage_password():
    """Şifre yönetimi"""
    if request.method == 'GET':
        # Şifre kaydedilmiş mi kontrol et
        return jsonify({
            'has_password': password_manager.has_password()
        })
    
    elif request.method == 'POST':
        # Şifreyi kaydet
        data = request.json
        password = data.get('password')
        
        if not password:
            return jsonify({
                'success': False,
                'message': 'Şifre gerekli!'
            }), 400
        
        # Şifreyi test et
        test_result = subprocess.run(
            ['sudo', '-S', 'echo', 'test'],
            input=f"{password}\n",
            text=True,
            capture_output=True
        )
        
        if test_result.returncode != 0:
            return jsonify({
                'success': False,
                'message': 'Hatalı şifre! Lütfen macOS şifrenizi doğru girin.'
            }), 400
        
        password_manager.save_password(password)
        return jsonify({
            'success': True,
            'message': 'Şifre güvenli şekilde kaydedildi!'
        })
    
    elif request.method == 'DELETE':
        # Şifreyi sil
        password_manager.delete_password()
        return jsonify({
            'success': True,
            'message': 'Kaydedilmiş şifre silindi!'
        })

@app.route('/api/shutdown', methods=['POST'])
def shutdown():
    """Uygulama ve sunucuyu kapat"""
    import signal
    import os
    
    print("\n" + "=" * 60)
    print("👋 Uygulama kullanıcı tarafından kapatılıyor...")
    print("=" * 60)
    
    # Flask sunucusunu kapat
    def shutdown_server():
        import time
        time.sleep(0.5)
        os.kill(os.getpid(), signal.SIGTERM)
    
    import threading
    threading.Thread(target=shutdown_server, daemon=True).start()
    
    return jsonify({'success': True, 'message': 'Uygulama kapatılıyor...'})

class BrowserCleaner:
    """Tarayıcı geçmişi ve verilerini temizleme sınıfı"""
    
    def __init__(self):
        self.home = os.path.expanduser('~')
        self.browsers = {
            'Chrome': {
                'history': f'{self.home}/Library/Application Support/Google/Chrome/Default/History',
                'cookies': f'{self.home}/Library/Application Support/Google/Chrome/Default/Cookies',
                'cache': f'{self.home}/Library/Caches/Google/Chrome',
                'local_storage': f'{self.home}/Library/Application Support/Google/Chrome/Default/Local Storage',
                'session_storage': f'{self.home}/Library/Application Support/Google/Chrome/Default/Session Storage',
                'databases': f'{self.home}/Library/Application Support/Google/Chrome/Default/databases',
                'indexeddb': f'{self.home}/Library/Application Support/Google/Chrome/Default/IndexedDB'
            },
            'Safari': {
                'history': f'{self.home}/Library/Safari/History.db',
                'cookies': f'{self.home}/Library/Cookies/Cookies.binarycookies',
                'cache': f'{self.home}/Library/Caches/com.apple.Safari',
                'local_storage': f'{self.home}/Library/Safari/LocalStorage',
                'databases': f'{self.home}/Library/Safari/Databases',
                'websitedata': f'{self.home}/Library/Safari/WebsiteData'
            },
            'Firefox': {
                'profile_path': f'{self.home}/Library/Application Support/Firefox/Profiles',
                'cache': f'{self.home}/Library/Caches/Firefox'
            }
        }
    
    def get_all_browsing_history(self):
        """Tüm tarayıcılardan geçmiş al"""
        all_sites = []
        
        # Chrome history
        chrome_sites = self._get_chrome_history()
        all_sites.extend(chrome_sites)
        
        # Safari history
        safari_sites = self._get_safari_history()
        all_sites.extend(safari_sites)
        
        # Firefox history
        firefox_sites = self._get_firefox_history()
        all_sites.extend(firefox_sites)
        
        # Domain bazlı grupla
        domain_map = {}
        for site in all_sites:
            domain = site['domain']
            if domain not in domain_map:
                domain_map[domain] = {
                    'domain': domain,
                    'title': site['title'],
                    'visit_count': 0,
                    'last_visit': site['last_visit'],
                    'browsers': set()
                }
            domain_map[domain]['visit_count'] += site['visit_count']
            domain_map[domain]['browsers'].add(site['browser'])
            if site['last_visit'] > domain_map[domain]['last_visit']:
                domain_map[domain]['last_visit'] = site['last_visit']
        
        # Liste formatına çevir
        result = []
        for domain, data in domain_map.items():
            data['browsers'] = list(data['browsers'])
            result.append(data)
        
        # En çok ziyaret edilene göre sırala
        result.sort(key=lambda x: x['visit_count'], reverse=True)
        
        return result
    
    def _get_chrome_history(self):
        """Chrome geçmişini oku"""
        sites = []
        history_path = self.browsers['Chrome']['history']
        
        if not os.path.exists(history_path):
            return sites
        
        try:
            # Temp kopyası oluştur (Chrome lock yapar)
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.db') as tmp:
                tmp_path = tmp.name
            
            shutil.copy2(history_path, tmp_path)
            
            conn = sqlite3.connect(tmp_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT url, title, visit_count, last_visit_time
                FROM urls
                ORDER BY visit_count DESC
                LIMIT 1000
            """)
            
            for row in cursor.fetchall():
                url, title, visit_count, last_visit = row
                parsed = urlparse(url)
                domain = parsed.netloc or parsed.path
                
                # Chrome timestamp'i normal timestamp'e çevir
                if last_visit:
                    last_visit_date = datetime(1601, 1, 1) + timedelta(microseconds=last_visit)
                    last_visit_str = last_visit_date.strftime('%Y-%m-%d %H:%M')
                else:
                    last_visit_str = 'Unknown'
                
                sites.append({
                    'domain': domain,
                    'title': title or domain,
                    'visit_count': visit_count,
                    'last_visit': last_visit_str,
                    'browser': 'Chrome'
                })
            
            conn.close()
            os.unlink(tmp_path)
            
        except Exception as e:
            print(f"Chrome history error: {e}")
        
        return sites
    
    def _get_safari_history(self):
        """Safari geçmişini oku"""
        sites = []
        history_path = self.browsers['Safari']['history']
        
        if not os.path.exists(history_path):
            return sites
        
        try:
            conn = sqlite3.connect(history_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT url, title, visit_count, visit_time
                FROM history_visits
                JOIN history_items ON history_visits.history_item = history_items.id
                ORDER BY visit_count DESC
                LIMIT 1000
            """)
            
            for row in cursor.fetchall():
                url, title, visit_count, visit_time = row
                parsed = urlparse(url)
                domain = parsed.netloc or parsed.path
                
                # Safari timestamp
                if visit_time:
                    last_visit_date = datetime(2001, 1, 1) + timedelta(seconds=visit_time)
                    last_visit_str = last_visit_date.strftime('%Y-%m-%d %H:%M')
                else:
                    last_visit_str = 'Unknown'
                
                sites.append({
                    'domain': domain,
                    'title': title or domain,
                    'visit_count': visit_count or 0,
                    'last_visit': last_visit_str,
                    'browser': 'Safari'
                })
            
            conn.close()
            
        except Exception as e:
            print(f"Safari history error: {e}")
        
        return sites
    
    def _get_firefox_history(self):
        """Firefox geçmişini oku"""
        sites = []
        profile_path = self.browsers['Firefox']['profile_path']
        
        if not os.path.exists(profile_path):
            return sites
        
        try:
            # Firefox profil klasörlerini tara
            for profile_dir in glob.glob(f"{profile_path}/*.default*"):
                places_db = os.path.join(profile_dir, 'places.sqlite')
                
                if not os.path.exists(places_db):
                    continue
                
                import tempfile
                with tempfile.NamedTemporaryFile(delete=False, suffix='.db') as tmp:
                    tmp_path = tmp.name
                
                shutil.copy2(places_db, tmp_path)
                
                conn = sqlite3.connect(tmp_path)
                cursor = conn.cursor()
                
                cursor.execute("""
                    SELECT url, title, visit_count, last_visit_date
                    FROM moz_places
                    ORDER BY visit_count DESC
                    LIMIT 1000
                """)
                
                for row in cursor.fetchall():
                    url, title, visit_count, last_visit = row
                    parsed = urlparse(url)
                    domain = parsed.netloc or parsed.path
                    
                    # Firefox timestamp (microseconds)
                    if last_visit:
                        last_visit_date = datetime.fromtimestamp(last_visit / 1000000)
                        last_visit_str = last_visit_date.strftime('%Y-%m-%d %H:%M')
                    else:
                        last_visit_str = 'Unknown'
                    
                    sites.append({
                        'domain': domain,
                        'title': title or domain,
                        'visit_count': visit_count or 0,
                        'last_visit': last_visit_str,
                        'browser': 'Firefox'
                    })
                
                conn.close()
                os.unlink(tmp_path)
        
        except Exception as e:
            print(f"Firefox history error: {e}")
        
        return sites
    
    def cleanup_site_data(self, domain, browsers, password):
        """Belirli bir site için tüm tarayıcı verilerini temizle"""
        deleted_items = []
        errors = []
        
        for browser in browsers:
            if browser == 'Chrome':
                result = self._cleanup_chrome(domain, password)
            elif browser == 'Safari':
                result = self._cleanup_safari(domain, password)
            elif browser == 'Firefox':
                result = self._cleanup_firefox(domain, password)
            else:
                continue
            
            deleted_items.extend(result['deleted'])
            errors.extend(result['errors'])
        
        return {
            'success': len(errors) == 0,
            'deleted_items': deleted_items,
            'errors': errors,
            'total_deleted': len(deleted_items)
        }
    
    def _cleanup_chrome(self, domain, password):
        """Chrome'dan site verilerini TAMAMEN temizle"""
        deleted = []
        errors = []
        
        try:
            # Chrome'u kapat
            subprocess.run(['killall', 'Google Chrome'], stderr=subprocess.DEVNULL, check=False)
            subprocess.run(['killall', 'Chrome'], stderr=subprocess.DEVNULL, check=False)
            
            import time
            time.sleep(1)
            
            # 1. History'den sil
            history_path = self.browsers['Chrome']['history']
            if os.path.exists(history_path):
                try:
                    conn = sqlite3.connect(history_path)
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM urls WHERE url LIKE ?", (f'%{domain}%',))
                    cursor.execute("DELETE FROM visits WHERE url IN (SELECT id FROM urls WHERE url LIKE ?)", (f'%{domain}%',))
                    cursor.execute("DELETE FROM keyword_search_terms WHERE url_id NOT IN (SELECT id FROM urls)")
                    conn.commit()
                    conn.close()
                    deleted.append(f"Chrome History: {domain}")
                except Exception as e:
                    errors.append(f"Chrome history error: {str(e)}")
            
            # 2. Cookies'den sil
            cookies_path = self.browsers['Chrome']['cookies']
            if os.path.exists(cookies_path):
                try:
                    conn = sqlite3.connect(cookies_path)
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM cookies WHERE host_key LIKE ? OR host_key LIKE ?", (f'%{domain}%', f'%.{domain}'))
                    conn.commit()
                    conn.close()
                    deleted.append(f"Chrome Cookies: {domain}")
                except Exception as e:
                    errors.append(f"Chrome cookies error: {str(e)}")
            
            # 3. Local Storage
            ls_path = self.browsers['Chrome']['local_storage']
            if os.path.exists(ls_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(ls_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(ls_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Chrome Local Storage: {item}")
            
            # 4. Session Storage
            ss_path = self.browsers['Chrome']['session_storage']
            if os.path.exists(ss_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(ss_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(ss_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Chrome Session Storage: {item}")
            
            # 5. IndexedDB
            idb_path = self.browsers['Chrome']['indexeddb']
            if os.path.exists(idb_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(idb_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(idb_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Chrome IndexedDB: {item}")
            
            # 6. Databases
            db_path = self.browsers['Chrome']['databases']
            if os.path.exists(db_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(db_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(db_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Chrome Database: {item}")
            
            # 7. Service Workers & Cache Storage
            service_worker_path = f'{self.home}/Library/Application Support/Google/Chrome/Default/Service Worker'
            if os.path.exists(service_worker_path):
                clean_domain = domain.replace('www.', '')
                for root, dirs, files in os.walk(service_worker_path):
                    for d in dirs:
                        if domain in d or clean_domain in d:
                            full_path = os.path.join(root, d)
                            result = subprocess.run(
                                ['sudo', '-S', 'rm', '-rf', full_path],
                                input=f"{password}\n",
                                text=True,
                                capture_output=True
                            )
                            if result.returncode == 0:
                                deleted.append(f"Chrome Service Worker: {d}")
            
            # 8. Cache temizleme
            cache_path = self.browsers['Chrome']['cache']
            if os.path.exists(cache_path):
                result = subprocess.run(
                    ['sudo', '-S', 'rm', '-rf', cache_path],
                    input=f"{password}\n",
                    text=True,
                    capture_output=True
                )
                if result.returncode == 0:
                    deleted.append(f"Chrome Cache cleared")
        
        except Exception as e:
            errors.append(f"Chrome cleanup error: {str(e)}")
        
        return {'deleted': deleted, 'errors': errors}
    
    def _cleanup_safari(self, domain, password):
        """Safari'den site verilerini TAMAMEN temizle"""
        deleted = []
        errors = []
        
        try:
            # Safari'yi kapat
            subprocess.run(['killall', 'Safari'], stderr=subprocess.DEVNULL, check=False)
            
            import time
            time.sleep(1)
            
            # 1. History'den sil
            history_path = self.browsers['Safari']['history']
            if os.path.exists(history_path):
                try:
                    conn = sqlite3.connect(history_path)
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM history_items WHERE url LIKE ?", (f'%{domain}%',))
                    cursor.execute("DELETE FROM history_visits WHERE history_item NOT IN (SELECT id FROM history_items)")
                    conn.commit()
                    conn.close()
                    deleted.append(f"Safari History: {domain}")
                except Exception as e:
                    errors.append(f"Safari history error: {str(e)}")
            
            # 2. Cookies (Safari uses binary cookies)
            cookies_path = f'{self.home}/Library/Cookies/Cookies.binarycookies'
            if os.path.exists(cookies_path):
                # Safari cookie formatı binary olduğu için tümünü temizlemek daha güvenli
                # (Spesifik cookie silmek için özel parser gerekir)
                result = subprocess.run(
                    ['sudo', '-S', 'rm', '-f', cookies_path],
                    input=f"{password}\n",
                    text=True,
                    capture_output=True
                )
                if result.returncode == 0:
                    deleted.append(f"Safari Cookies cleared")
            
            # 3. LocalStorage
            ls_path = self.browsers['Safari']['local_storage']
            if os.path.exists(ls_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(ls_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(ls_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Safari LocalStorage: {item}")
            
            # 4. Databases
            db_path = self.browsers['Safari']['databases']
            if os.path.exists(db_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(db_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(db_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Safari Database: {item}")
            
            # 5. WebsiteData (IndexedDB, Cache, etc.)
            websitedata_path = self.browsers['Safari']['websitedata']
            if os.path.exists(websitedata_path):
                clean_domain = domain.replace('www.', '')
                for item in os.listdir(websitedata_path):
                    if domain in item or clean_domain in item:
                        full_path = os.path.join(websitedata_path, item)
                        result = subprocess.run(
                            ['sudo', '-S', 'rm', '-rf', full_path],
                            input=f"{password}\n",
                            text=True,
                            capture_output=True
                        )
                        if result.returncode == 0:
                            deleted.append(f"Safari Website Data: {item}")
            
            # 6. Cache
            cache_path = self.browsers['Safari']['cache']
            if os.path.exists(cache_path):
                result = subprocess.run(
                    ['sudo', '-S', 'rm', '-rf', cache_path],
                    input=f"{password}\n",
                    text=True,
                    capture_output=True
                )
                if result.returncode == 0:
                    deleted.append(f"Safari Cache cleared")
        
        except Exception as e:
            errors.append(f"Safari cleanup error: {str(e)}")
        
        return {'deleted': deleted, 'errors': errors}
    
    def _cleanup_firefox(self, domain, password):
        """Firefox'tan site verilerini TAMAMEN temizle"""
        deleted = []
        errors = []
        
        try:
            # Firefox'u kapat
            subprocess.run(['killall', 'firefox'], stderr=subprocess.DEVNULL, check=False)
            subprocess.run(['killall', 'Firefox'], stderr=subprocess.DEVNULL, check=False)
            
            import time
            time.sleep(1)  # Firefox'un tamamen kapanmasını bekle
            
            profile_path = self.browsers['Firefox']['profile_path']
            if os.path.exists(profile_path):
                for profile_dir in glob.glob(f"{profile_path}/*.default*"):
                    
                    # 1. places.sqlite (history & bookmarks)
                    places_db = os.path.join(profile_dir, 'places.sqlite')
                    if os.path.exists(places_db):
                        try:
                            conn = sqlite3.connect(places_db)
                            cursor = conn.cursor()
                            # History'den sil
                            cursor.execute("DELETE FROM moz_places WHERE url LIKE ?", (f'%{domain}%',))
                            cursor.execute("DELETE FROM moz_historyvisits WHERE place_id NOT IN (SELECT id FROM moz_places)")
                            # Input history'den sil
                            cursor.execute("DELETE FROM moz_inputhistory WHERE place_id NOT IN (SELECT id FROM moz_places)")
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox History: {domain}")
                        except Exception as e:
                            errors.append(f"Firefox places.sqlite error: {str(e)}")
                    
                    # 2. cookies.sqlite
                    cookies_db = os.path.join(profile_dir, 'cookies.sqlite')
                    if os.path.exists(cookies_db):
                        try:
                            conn = sqlite3.connect(cookies_db)
                            cursor = conn.cursor()
                            cursor.execute("DELETE FROM moz_cookies WHERE host LIKE ? OR host LIKE ?", (f'%{domain}%', f'%.{domain}'))
                            cursor.execute("DELETE FROM moz_cookies WHERE baseDomain LIKE ?", (f'%{domain}%',))
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox Cookies: {domain}")
                        except Exception as e:
                            errors.append(f"Firefox cookies error: {str(e)}")
                    
                    # 3. permissions.sqlite (site permissions)
                    permissions_db = os.path.join(profile_dir, 'permissions.sqlite')
                    if os.path.exists(permissions_db):
                        try:
                            conn = sqlite3.connect(permissions_db)
                            cursor = conn.cursor()
                            cursor.execute("DELETE FROM moz_perms WHERE origin LIKE ?", (f'%{domain}%',))
                            cursor.execute("DELETE FROM moz_hosts WHERE host LIKE ?", (f'%{domain}%',))
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox Permissions: {domain}")
                        except Exception as e:
                            pass  # Bu db olmayabilir
                    
                    # 4. content-prefs.sqlite (site preferences)
                    content_prefs_db = os.path.join(profile_dir, 'content-prefs.sqlite')
                    if os.path.exists(content_prefs_db):
                        try:
                            conn = sqlite3.connect(content_prefs_db)
                            cursor = conn.cursor()
                            cursor.execute("DELETE FROM prefs WHERE setting LIKE ?", (f'%{domain}%',))
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox Content Prefs: {domain}")
                        except Exception as e:
                            pass
                    
                    # 5. webappsstore.sqlite (localStorage)
                    localstorage_db = os.path.join(profile_dir, 'webappsstore.sqlite')
                    if os.path.exists(localstorage_db):
                        try:
                            conn = sqlite3.connect(localstorage_db)
                            cursor = conn.cursor()
                            cursor.execute("DELETE FROM webappsstore2 WHERE originKey LIKE ? OR originKey LIKE ?", (f'%{domain}%', f'%.{domain}%'))
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox LocalStorage: {domain}")
                        except Exception as e:
                            errors.append(f"Firefox localStorage error: {str(e)}")
                    
                    # 6. formhistory.sqlite (form data)
                    formhistory_db = os.path.join(profile_dir, 'formhistory.sqlite')
                    if os.path.exists(formhistory_db):
                        try:
                            conn = sqlite3.connect(formhistory_db)
                            cursor = conn.cursor()
                            cursor.execute("DELETE FROM moz_formhistory WHERE guid IN (SELECT guid FROM moz_formhistory)")
                            conn.commit()
                            conn.close()
                            deleted.append(f"Firefox Form History cleared")
                        except Exception as e:
                            pass
                    
                    # 7. storage/default/* (IndexedDB, Cache API, etc.)
                    storage_path = os.path.join(profile_dir, 'storage', 'default')
                    if os.path.exists(storage_path):
                        for item in os.listdir(storage_path):
                            # Firefox storage klasör formatı: "https+++domain.com"
                            clean_domain = domain.replace('www.', '')
                            if clean_domain in item or domain in item:
                                full_path = os.path.join(storage_path, item)
                                try:
                                    result = subprocess.run(
                                        ['sudo', '-S', 'rm', '-rf', full_path],
                                        input=f"{password}\n",
                                        text=True,
                                        capture_output=True
                                    )
                                    if result.returncode == 0:
                                        deleted.append(f"Firefox Storage: {item}")
                                except Exception as e:
                                    errors.append(f"Firefox storage error: {str(e)}")
                    
                    # 8. storage/permanent/* (persistent storage)
                    permanent_storage = os.path.join(profile_dir, 'storage', 'permanent')
                    if os.path.exists(permanent_storage):
                        for item in os.listdir(permanent_storage):
                            clean_domain = domain.replace('www.', '')
                            if clean_domain in item or domain in item:
                                full_path = os.path.join(permanent_storage, item)
                                try:
                                    result = subprocess.run(
                                        ['sudo', '-S', 'rm', '-rf', full_path],
                                        input=f"{password}\n",
                                        text=True,
                                        capture_output=True
                                    )
                                    if result.returncode == 0:
                                        deleted.append(f"Firefox Permanent Storage: {item}")
                                except Exception as e:
                                    pass
                    
                    # 9. storage/temporary/* (temporary storage)
                    temp_storage = os.path.join(profile_dir, 'storage', 'temporary')
                    if os.path.exists(temp_storage):
                        for item in os.listdir(temp_storage):
                            clean_domain = domain.replace('www.', '')
                            if clean_domain in item or domain in item:
                                full_path = os.path.join(temp_storage, item)
                                try:
                                    result = subprocess.run(
                                        ['sudo', '-S', 'rm', '-rf', full_path],
                                        input=f"{password}\n",
                                        text=True,
                                        capture_output=True
                                    )
                                    if result.returncode == 0:
                                        deleted.append(f"Firefox Temp Storage: {item}")
                                except Exception as e:
                                    pass
                    
                    # 10. sessionstore files (session data)
                    session_files = ['sessionstore.jsonlz4', 'sessionstore-backups']
                    for session_file in session_files:
                        session_path = os.path.join(profile_dir, session_file)
                        if os.path.exists(session_path):
                            try:
                                result = subprocess.run(
                                    ['sudo', '-S', 'rm', '-rf', session_path],
                                    input=f"{password}\n",
                                    text=True,
                                    capture_output=True
                                )
                                if result.returncode == 0:
                                    deleted.append(f"Firefox Session: {session_file}")
                            except Exception as e:
                                pass
                    
                    # 11. Cache temizleme
                    cache_dirs = [
                        os.path.join(profile_dir, 'cache2'),
                        os.path.join(profile_dir, 'startupCache'),
                        os.path.join(profile_dir, 'OfflineCache')
                    ]
                    
                    for cache_dir in cache_dirs:
                        if os.path.exists(cache_dir):
                            try:
                                result = subprocess.run(
                                    ['sudo', '-S', 'rm', '-rf', cache_dir],
                                    input=f"{password}\n",
                                    text=True,
                                    capture_output=True
                                )
                                if result.returncode == 0:
                                    deleted.append(f"Firefox Cache: {os.path.basename(cache_dir)}")
                            except Exception as e:
                                pass
        
        except Exception as e:
            errors.append(f"Firefox cleanup error: {str(e)}")
        
        return {'deleted': deleted, 'errors': errors}

# Browser cleaner instance
browser_cleaner = BrowserCleaner()

if __name__ == '__main__':
    import webbrowser
    import threading
    
    PORT = 4747
    
    # Uyarı: Bu uygulama sudo gerektiriyor
    print("=" * 60)
    print("🔥 POWERFUL MACOS UNINSTALLER")
    print("=" * 60)
    print("⚠️  Bu uygulama SUDO yetkisi gerektirir!")
    print("⚠️  Dosyaları kalıcı olarak siler!")
    print("=" * 60)
    print(f"\n🌌 Sunucu başlatılıyor: http://localhost:{PORT}\n")
    
    # Tarayıcıyı otomatik aç
    def open_browser():
        import time
        time.sleep(1.5)  # Sunucunun başlamasını bekle
        webbrowser.open(f'http://localhost:{PORT}')
    
    threading.Thread(target=open_browser, daemon=True).start()
    
    app.run(debug=False, host='0.0.0.0', port=PORT)
