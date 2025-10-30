// Global değişkenler
let allApps = [];
let currentApp = null;
let allSites = [];
let currentSite = null;
let hasStoredPassword = false;  // Kaydedilmiş şifre var mı?

// DOM elementleri
const appList = document.getElementById('appList');
const loadingSpinner = document.getElementById('loadingSpinner');
const refreshBtn = document.getElementById('refreshBtn');
const searchInput = document.getElementById('searchInput');
const appCount = document.getElementById('appCount');

// Browser tab elementleri
const siteList = document.getElementById('siteList');
const loadingBrowserSpinner = document.getElementById('loadingBrowserSpinner');
const refreshBrowserBtn = document.getElementById('refreshBrowserBtn');
const searchSiteInput = document.getElementById('searchSiteInput');
const siteCount = document.getElementById('siteCount');

// Modal elementleri
const detailModal = document.getElementById('detailModal');
const siteModal = document.getElementById('siteModal');
const resultModal = document.getElementById('resultModal');
const settingsModal = document.getElementById('settingsModal');
const closeBtn = document.querySelector('.close');
const closeSiteBtn = document.querySelector('.close-site');
const closeResultBtn = document.querySelector('.close-result');
const closeSettingsBtn = document.querySelector('.close-settings');
const uninstallBtn = document.getElementById('uninstallBtn');
const cleanupSiteBtn = document.getElementById('cleanupSiteBtn');
const cancelBtn = document.getElementById('cancelBtn');
const cancelSiteBtn = document.getElementById('cancelSiteBtn');
const closeResultBtnBottom = document.getElementById('closeResultBtn');

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    checkStoredPassword();  // İlk başlangıçta şifre kontrolü
    loadApps();
    
    // Tab switching
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', () => switchTab(btn.dataset.tab));
    });
    
    // Settings button
    document.getElementById('settingsBtn').addEventListener('click', openSettings);
    
    // Shutdown button
    document.getElementById('shutdownBtn').addEventListener('click', shutdownApp);
    
    // App tab
    refreshBtn.addEventListener('click', loadApps);
    searchInput.addEventListener('input', filterApps);
    uninstallBtn.addEventListener('click', confirmUninstall);
    cancelBtn.addEventListener('click', closeModal);
    closeBtn.addEventListener('click', closeModal);
    
    // Browser tab
    refreshBrowserBtn.addEventListener('click', loadBrowserHistory);
    searchSiteInput.addEventListener('input', filterSites);
    cleanupSiteBtn.addEventListener('click', confirmCleanup);
    cancelSiteBtn.addEventListener('click', closeSiteModal);
    closeSiteBtn.addEventListener('click', closeSiteModal);
    
    // Result modal
    closeResultBtn.addEventListener('click', closeResultModal);
    closeResultBtnBottom.addEventListener('click', closeResultModal);
    
    // Settings modal
    closeSettingsBtn.addEventListener('click', closeSettingsModal);
    document.getElementById('closeSettingsBtn').addEventListener('click', closeSettingsModal);
    document.getElementById('savePasswordBtn').addEventListener('click', savePassword);
    document.getElementById('deletePasswordBtn').addEventListener('click', deletePassword);
    
    // Modal dışına tıklanınca kapat
    window.addEventListener('click', (e) => {
        if (e.target === detailModal) closeModal();
        if (e.target === siteModal) closeSiteModal();
        if (e.target === resultModal) closeResultModal();
        if (e.target === settingsModal) closeSettingsModal();
    });
});

// Uygulamaları yükle
async function loadApps() {
    showLoading(true);
    appList.innerHTML = '';
    
    try {
        const response = await fetch('/api/apps');
        const data = await response.json();
        
        allApps = data.apps;
        appCount.textContent = data.total;
        
        displayApps(allApps);
    } catch (error) {
        console.error('Hata:', error);
        appList.innerHTML = '<p style="color: #ff6b6b; text-align: center;">Uygulamalar yüklenirken hata oluştu!</p>';
    } finally {
        showLoading(false);
    }
}

// Uygulamaları göster
function displayApps(apps) {
    appList.innerHTML = '';
    
    if (apps.length === 0) {
        appList.innerHTML = '<p style="color: #b0b0b0; text-align: center; grid-column: 1/-1;">Uygulama bulunamadı.</p>';
        return;
    }
    
    apps.forEach(app => {
        const card = createAppCard(app);
        appList.appendChild(card);
    });
}

// Uygulama kartı oluştur
function createAppCard(app) {
    const card = document.createElement('div');
    card.className = 'app-card';
    card.innerHTML = `
        <h3>${app.name}</h3>
        <p class="app-size">📦 ${app.size}</p>
        <p>📍 ${app.path}</p>
        <p>🏷️ v${app.version}</p>
    `;
    
    card.addEventListener('click', () => showAppDetails(app));
    
    return card;
}

// Uygulama detaylarını göster
async function showAppDetails(app) {
    currentApp = app;
    
    // Modal bilgilerini doldur
    document.getElementById('modalAppName').textContent = app.name;
    document.getElementById('modalAppPath').textContent = app.path;
    document.getElementById('modalAppVersion').textContent = app.version;
    document.getElementById('modalAppSize').textContent = app.size;
    document.getElementById('modalAppBundleId').textContent = app.bundle_id || 'Bilinmiyor';
    
    // İlişkili dosyaları yükle
    await loadRelatedFiles(app);
    
    // Modal'ı aç
    detailModal.classList.add('active');
}

// İlişkili dosyaları yükle
async function loadRelatedFiles(app) {
    const loadingRelated = document.getElementById('loadingRelated');
    const relatedFilesList = document.getElementById('relatedFilesList');
    const relatedFilesCount = document.getElementById('relatedFilesCount');
    
    loadingRelated.classList.add('active');
    relatedFilesList.innerHTML = '';
    
    try {
        const response = await fetch('/api/app/details', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                name: app.name,
                bundle_id: app.bundle_id
            })
        });
        
        const data = await response.json();
        relatedFilesCount.textContent = data.total_files;
        
        if (data.related_files.length === 0) {
            relatedFilesList.innerHTML = '<p style="color: #888; text-align: center;">İlişkili dosya bulunamadı.</p>';
        } else {
            data.related_files.forEach(file => {
                const fileItem = document.createElement('div');
                fileItem.className = 'file-item';
                fileItem.innerHTML = `
                    <div class="file-path">${file.path}</div>
                    <div class="file-meta">${file.type} • ${file.size}</div>
                `;
                relatedFilesList.appendChild(fileItem);
            });
        }
    } catch (error) {
        console.error('Hata:', error);
        relatedFilesList.innerHTML = '<p style="color: #ff6b6b;">Dosyalar yüklenirken hata oluştu!</p>';
    } finally {
        loadingRelated.classList.remove('active');
    }
}

// Uninstall işlemini onayla
function confirmUninstall() {
    if (!currentApp) return;
    
    let password = document.getElementById('passwordInput').value;
    
    // Eğer kullanıcı şifre girmediyse ve kayıtlı şifre yoksa uyar
    if (!password && !hasStoredPassword) {
        alert('⚠️ Lütfen macOS şifrenizi girin veya ayarlardan şifrenizi kaydedin!');
        document.getElementById('passwordInput').focus();
        return;
    }
    
    const confirmed = confirm(
        `⚠️ DİKKAT!\n\n${currentApp.name} uygulaması ve TÜM ilişkili dosyalar KALICI olarak silinecek!\n\nBu işlem GERİ ALINAMAZ!\n\nDevam etmek istediğinize emin misiniz?`
    );
    
    if (confirmed) {
        performUninstall(password);
    }
}

// Uninstall işlemini gerçekleştir
async function performUninstall(password) {
    if (!currentApp) return;
    
    // Butonu devre dışı bırak
    uninstallBtn.disabled = true;
    uninstallBtn.textContent = '⏳ Siliniyor...';
    
    try {
        const response = await fetch('/api/app/uninstall', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                path: currentApp.path,
                name: currentApp.name,
                bundle_id: currentApp.bundle_id,
                password: password
            })
        });
        
        const result = await response.json();
        
        // Sonuç modal'ını göster
        showResult(result);
        
        // Modal'ı kapat
        closeModal();
        
        // Uygulamaları yenile
        setTimeout(() => {
            loadApps();
        }, 1000);
        
    } catch (error) {
        console.error('Hata:', error);
        alert('❌ Silme işlemi sırasında hata oluştu!\n\n' + error.message);
    } finally {
        uninstallBtn.disabled = false;
        uninstallBtn.textContent = '🗑️ TAMAMEN SİL';
    }
}

// Sonuç göster
function showResult(result) {
    const resultTitle = document.getElementById('resultTitle');
    const resultContent = document.getElementById('resultContent');
    
    if (result.success) {
        resultTitle.textContent = '✅ Başarılı!';
        resultTitle.className = 'result-success';
        
        let html = `<p style="margin-bottom: 20px; font-size: 1.2em;">
            <strong>${result.total_deleted}</strong> öğe başarıyla silindi.
        </p>`;
        
        if (result.deleted_items.length > 0) {
            html += '<h4 style="color: #4ecdc4; margin: 15px 0;">Silinen Öğeler:</h4>';
            result.deleted_items.forEach(item => {
                html += `<div class="deleted-item">${item}</div>`;
            });
        }
        
        resultContent.innerHTML = html;
    } else {
        resultTitle.textContent = '⚠️ Kısmi Başarı';
        resultTitle.className = 'result-error';
        
        let html = `<p style="margin-bottom: 20px;">
            <strong>${result.total_deleted}</strong> öğe silindi, ancak bazı hatalar oluştu.
        </p>`;
        
        if (result.deleted_items.length > 0) {
            html += '<h4 style="color: #4ecdc4; margin: 15px 0;">Silinen Öğeler:</h4>';
            result.deleted_items.forEach(item => {
                html += `<div class="deleted-item">${item}</div>`;
            });
        }
        
        if (result.errors.length > 0) {
            html += '<h4 style="color: #ff6b6b; margin: 15px 0;">Hatalar:</h4>';
            result.errors.forEach(error => {
                html += `<div class="error-item">${error}</div>`;
            });
        }
        
        resultContent.innerHTML = html;
    }
    
    resultModal.classList.add('active');
}

// Arama filtresi
function filterApps() {
    const searchTerm = searchInput.value.toLowerCase();
    
    if (searchTerm === '') {
        displayApps(allApps);
        return;
    }
    
    const filtered = allApps.filter(app => 
        app.name.toLowerCase().includes(searchTerm) ||
        app.path.toLowerCase().includes(searchTerm)
    );
    
    displayApps(filtered);
}

// Modal işlemleri
function closeModal() {
    detailModal.classList.remove('active');
    currentApp = null;
    // Şifre alanını temizle
    document.getElementById('passwordInput').value = '';
}

function closeResultModal() {
    resultModal.classList.remove('active');
}

function showLoading(show) {
    if (show) {
        loadingSpinner.classList.add('active');
        appList.style.display = 'none';
    } else {
        loadingSpinner.classList.remove('active');
        appList.style.display = 'grid';
    }
}

// ===== BROWSER HISTORY FUNCTIONS =====

// Tab switching
function switchTab(tabName) {
    // Update buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    
    // Update content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(`${tabName}Tab`).classList.add('active');
    
    // Load data if needed
    if (tabName === 'browser' && allSites.length === 0) {
        loadBrowserHistory();
    }
}

// Tarayıcı geçmişini yükle
async function loadBrowserHistory() {
    showBrowserLoading(true);
    siteList.innerHTML = '';
    
    try {
        const response = await fetch('/api/browser/history');
        const data = await response.json();
        
        allSites = data.sites;
        siteCount.textContent = data.total;
        
        displaySites(allSites);
    } catch (error) {
        console.error('Hata:', error);
        siteList.innerHTML = '<p style="color: #ff6b6b; text-align: center;">Tarayıcı geçmişi yüklenirken hata oluştu!</p>';
    } finally {
        showBrowserLoading(false);
    }
}

// Siteleri göster
function displaySites(sites) {
    siteList.innerHTML = '';
    
    if (sites.length === 0) {
        siteList.innerHTML = '<p style="color: #b0b0b0; text-align: center; grid-column: 1/-1;">Site bulunamadı.</p>';
        return;
    }
    
    sites.forEach(site => {
        const card = createSiteCard(site);
        siteList.appendChild(card);
    });
}

// Site kartı oluştur
function createSiteCard(site) {
    const card = document.createElement('div');
    card.className = 'site-card';
    
    const browserBadges = site.browsers.map(b => 
        `<span class="browser-badge">${b}</span>`
    ).join('');
    
    card.innerHTML = `
        <h3>${site.domain}</h3>
        <p class="site-visits">📊 ${site.visit_count} ziyaret</p>
        <p>📅 ${site.last_visit}</p>
        <div class="site-browsers">
            ${browserBadges}
        </div>
    `;
    
    card.addEventListener('click', () => showSiteDetails(site));
    
    return card;
}

// Site detaylarını göster
function showSiteDetails(site) {
    currentSite = site;
    
    document.getElementById('modalSiteName').textContent = site.title;
    document.getElementById('modalSiteDomain').textContent = site.domain;
    document.getElementById('modalSiteVisits').textContent = site.visit_count;
    document.getElementById('modalSiteLastVisit').textContent = site.last_visit;
    document.getElementById('modalSiteBrowsers').textContent = site.browsers.join(', ');
    
    siteModal.classList.add('active');
}

// Cleanup işlemini onayla
function confirmCleanup() {
    if (!currentSite) return;
    
    let password = document.getElementById('sitePasswordInput').value;
    
    // Eğer kullanıcı şifre girmediyse ve kayıtlı şifre yoksa uyar
    if (!password && !hasStoredPassword) {
        alert('⚠️ Lütfen macOS şifrenizi girin veya ayarlardan şifrenizi kaydedin!');
        document.getElementById('sitePasswordInput').focus();
        return;
    }
    
    const confirmed = confirm(
        `⚠️ DİKKAT!\n\n${currentSite.domain} sitesine ait TÜM veriler tüm tarayıcılardan KALICI olarak silinecek!\n\n- Geçmiş\n- Çerezler\n- Cache\n- Local/Session Storage\n- Veritabanları\n\nBu işlem GERİ ALINAMAZ!\n\nDevam etmek istediğinize emin misiniz?`
    );
    
    if (confirmed) {
        performCleanup(password);
    }
}

// Cleanup işlemini gerçekleştir
async function performCleanup(password) {
    if (!currentSite) return;
    
    cleanupSiteBtn.disabled = true;
    cleanupSiteBtn.textContent = '⏳ Temizleniyor...';
    
    try {
        const response = await fetch('/api/browser/cleanup', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                domain: currentSite.domain,
                browsers: currentSite.browsers,
                password: password
            })
        });
        
        const result = await response.json();
        
        showResult(result);
        closeSiteModal();
        
        setTimeout(() => {
            loadBrowserHistory();
        }, 1000);
        
    } catch (error) {
        console.error('Hata:', error);
        alert('❌ Temizleme işlemi sırasında hata oluştu!\n\n' + error.message);
    } finally {
        cleanupSiteBtn.disabled = false;
        cleanupSiteBtn.textContent = '🧹 TÜM VERİLERİ TEMİZLE';
    }
}

// Site arama filtresi
function filterSites() {
    const searchTerm = searchSiteInput.value.toLowerCase();
    
    if (searchTerm === '') {
        displaySites(allSites);
        return;
    }
    
    const filtered = allSites.filter(site => 
        site.domain.toLowerCase().includes(searchTerm) ||
        site.title.toLowerCase().includes(searchTerm)
    );
    
    displaySites(filtered);
}

// Site modal işlemleri
function closeSiteModal() {
    siteModal.classList.remove('active');
    currentSite = null;
    document.getElementById('sitePasswordInput').value = '';
}

function showBrowserLoading(show) {
    if (show) {
        loadingBrowserSpinner.classList.add('active');
        siteList.style.display = 'none';
    } else {
        loadingBrowserSpinner.classList.remove('active');
        siteList.style.display = 'grid';
    }
}

// ===== SETTINGS FUNCTIONS =====

// Kaydedilmiş şifre kontrolü
async function checkStoredPassword() {
    try {
        const response = await fetch('/api/settings/password');
        const data = await response.json();
        hasStoredPassword = data.has_password;
        
        // Eğer şifre kaydedilmişse, modal'daki şifre alanlarını opsiyonel yap
        if (hasStoredPassword) {
            updatePasswordUI(true);
        }
    } catch (error) {
        console.error('Password check error:', error);
    }
}

// Ayarlar modal'ını aç
async function openSettings() {
    // Şifre durumunu kontrol et
    try {
        const response = await fetch('/api/settings/password');
        const data = await response.json();
        hasStoredPassword = data.has_password;
        
        // UI güncelle
        updateSettingsUI(hasStoredPassword);
        
        settingsModal.classList.add('active');
    } catch (error) {
        console.error('Settings error:', error);
    }
}

// Settings UI güncelle
function updateSettingsUI(hasPassword) {
    const passwordNotSaved = document.getElementById('passwordNotSaved');
    const passwordSaved = document.getElementById('passwordSaved');
    
    if (hasPassword) {
        passwordNotSaved.style.display = 'none';
        passwordSaved.style.display = 'block';
    } else {
        passwordNotSaved.style.display = 'block';
        passwordSaved.style.display = 'none';
    }
}

// Şifre UI güncelle (modal'lardaki şifre alanları)
function updatePasswordUI(hasPassword) {
    const passwordSections = document.querySelectorAll('.password-section');
    passwordSections.forEach(section => {
        if (hasPassword) {
            // Şifre alanlarını gizle veya opsiyonel yap
            const hint = section.querySelector('.password-hint');
            if (hint) {
                hint.textContent = '✅ Kayıtlı şifre kullanılacak (isteğe bağlı olarak buraya da girebilirsiniz)';
                hint.style.color = '#4ecdc4';
            }
        } else {
            const hint = section.querySelector('.password-hint');
            if (hint) {
                hint.textContent = '⚠️ Sudo işlemleri için admin şifreniz gerekli';
                hint.style.color = '#ff6b6b';
            }
        }
    });
}

// Şifreyi kaydet
async function savePassword() {
    const password = document.getElementById('settingsPasswordInput').value;
    
    if (!password) {
        alert('⚠️ Lütfen şifrenizi girin!');
        return;
    }
    
    const saveBtn = document.getElementById('savePasswordBtn');
    saveBtn.disabled = true;
    saveBtn.textContent = '⌛ Kaydediliyor...';
    
    try {
        const response = await fetch('/api/settings/password', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ password: password })
        });
        
        const result = await response.json();
        
        if (result.success) {
            alert('✅ ' + result.message);
            hasStoredPassword = true;
            updateSettingsUI(true);
            updatePasswordUI(true);
            document.getElementById('settingsPasswordInput').value = '';
        } else {
            alert('❌ ' + result.message);
        }
    } catch (error) {
        console.error('Save password error:', error);
        alert('❌ Şifre kaydedilirken hata oluştu!');
    } finally {
        saveBtn.disabled = false;
        saveBtn.textContent = '✅ Şifreyi Kaydet ve Koru';
    }
}

// Şifreyi sil
async function deletePassword() {
    const confirmed = confirm(
        '⚠️ Kaydedilmiş Şifre Silinecek!\n\nBundan sonra her işlemde şifrenizi tekrar girmeniz gerekecek.\n\nDevam etmek istiyor musunuz?'
    );
    
    if (!confirmed) return;
    
    const deleteBtn = document.getElementById('deletePasswordBtn');
    deleteBtn.disabled = true;
    deleteBtn.textContent = '⌛ Siliniyor...';
    
    try {
        const response = await fetch('/api/settings/password', {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        if (result.success) {
            alert('✅ ' + result.message);
            hasStoredPassword = false;
            updateSettingsUI(false);
            updatePasswordUI(false);
        } else {
            alert('❌ Şifre silinirken hata oluştu!');
        }
    } catch (error) {
        console.error('Delete password error:', error);
        alert('❌ Şifre silinirken hata oluştu!');
    } finally {
        deleteBtn.disabled = false;
        deleteBtn.textContent = '🗑️ Kaydedilen Şifreyi Sil';
    }
}

// Settings modal'ı kapat
function closeSettingsModal() {
    settingsModal.classList.remove('active');
    document.getElementById('settingsPasswordInput').value = '';
}

// ===== SHUTDOWN FUNCTION =====

async function shutdownApp() {
    const confirmed = confirm(
        '👋 Uygulama Kapatma\n\nUygulama ve Terminal penceresi kapatilacak.\n\nEmin misiniz?'
    );
    
    if (!confirmed) return;
    
    try {
        // Kapatma mesajı göster
        document.body.innerHTML = `
            <div style="
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 100vh;
                background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
                color: white;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            ">
                <h1 style="font-size: 3em; margin-bottom: 20px;">👋 Görüşmek Üzere!</h1>
                <p style="font-size: 1.5em; color: #b0b0b0;">Uygulama kapatılıyor...</p>
                <p style="font-size: 1em; color: #888; margin-top: 20px;">Terminal penceresi otomatik kapanacak</p>
            </div>
        `;
        
        // Sunucuyu kapat
        await fetch('/api/shutdown', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        // Biraz bekle ve pencereyi kapat
        setTimeout(() => {
            window.close();
        }, 2000);
        
    } catch (error) {
        console.error('Shutdown error:', error);
        alert('❌ Uygulama kapatılırken hata oluştu!\n\nTerminal penceresinde Ctrl+C yapabilirsiniz.');
    }
}
