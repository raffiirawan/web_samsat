from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

app = Flask(__name__)
app.secret_key = 'samsatgo-secret-key-2026'

# ─── Dummy User Database ───────────────────────────────────────
USERS = {
    'user@example.com': {
        'password': 'password123',
        'name': 'Budi Santoso',
        'phone': '081234567890',
    }
}

# ─── Login Required Decorator ──────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user' not in session:
            flash('Silakan login terlebih dahulu untuk mengakses halaman ini.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# ─── Public Routes ─────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/informasi')
def informasi():
    return render_template('informasi.html')

# ─── Auth Routes ───────────────────────────────────────────────
@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user' in session:
        return redirect(url_for('index'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        user = USERS.get(email)
        if user and user['password'] == password:
            session['user'] = {'email': email, 'name': user['name']}
            flash('Selamat datang, ' + user['name'] + '!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        flash('Email atau kata sandi salah.', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user' in session:
        return redirect(url_for('index'))
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        if email in USERS:
            flash('Email sudah terdaftar.', 'error')
        elif not name or not email or not password:
            flash('Semua field wajib diisi.', 'error')
        else:
            USERS[email] = {'password': password, 'name': name, 'phone': ''}
            session['user'] = {'email': email, 'name': name}
            flash('Akun berhasil dibuat! Selamat datang, ' + name + '!', 'success')
            return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('Anda telah keluar.', 'info')
    return redirect(url_for('index'))

# ─── Protected Routes ──────────────────────────────────────────
@app.route('/cek-pajak', methods=['GET', 'POST'])
@login_required
def cek_pajak():
    result = None
    if request.method == 'POST':
        nrkb = request.form.get('nrkb', '').strip()
        no_rangka = request.form.get('no_rangka', '').strip()
        nik = request.form.get('nik', '').strip()
        if nrkb and no_rangka and nik:
            result = {
                'nrkb': nrkb,
                'no_rangka': no_rangka,
                'merk': 'Toyota',
                'tipe': 'Avanza 1.3 G',
                'tahun': '2021',
                'pajak_pokok': 'Rp 2.150.000',
                'denda': 'Rp 0',
                'total': 'Rp 2.150.000',
                'jatuh_tempo': '15 Mei 2026',
                'status': 'Belum Bayar',
            }
    return render_template('cek_pajak.html', result=result)

@app.route('/pajak-5-tahunan', methods=['GET', 'POST'])
@login_required
def pajak_5_tahunan():
    step = request.args.get('step', '1')
    result = None
    if request.method == 'POST':
        lokasi = request.form.get('lokasi', '')
        tanggal = request.form.get('tanggal', '')
        if lokasi and tanggal:
            result = {'lokasi': lokasi, 'tanggal': tanggal}
            step = '2'
    return render_template('pajak_5_tahunan.html', result=result, step=step)

@app.route('/cek-denda', methods=['GET', 'POST'])
@login_required
def cek_denda():
    result = None
    if request.method == 'POST':
        no_polisi = request.form.get('no_polisi', '').strip()
        no_rangka = request.form.get('no_rangka', '').strip()
        no_mesin = request.form.get('no_mesin', '').strip()
        wilayah = request.form.get('wilayah', '').strip()
        if no_polisi and no_rangka:
            result = {
                'no_polisi': no_polisi,
                'no_rangka': no_rangka,
                'no_mesin': no_mesin,
                'lokasi': wilayah or 'Surabaya',
                'pelanggaran': 'Melanggar Lampu Merah',
                'tanggal': '20 April 2026',
                'denda': 'Rp 500.000',
                'status': 'Belum Dibayar',
            }
    return render_template('cek_denda.html', result=result)

@app.route('/cek-tilang')
@login_required
def cek_tilang():
    # Dummy tilang data (dari session / query param)
    data = {
        'no_polisi': request.args.get('no_polisi', 'X 1234 ABC'),
        'no_rangka': 'BMTH2020',
        'no_mesin': '98765',
        'lokasi': request.args.get('lokasi', 'Atlantis'),
        'pelanggaran': 'Melanggar Lampu Merah',
        'tanggal': '20 April 2026',
        'denda': 'Rp 500.000',
    }
    return render_template('cek_tilang.html', data=data)

@app.route('/informasi-kendaraan', methods=['GET', 'POST'])
@login_required
def informasi_kendaraan():
    result = None
    if request.method == 'POST':
        no_polisi = request.form.get('no_polisi', '').strip()
        nrkb = request.form.get('nrkb', '').strip()
        no_rangka = request.form.get('no_rangka', '').strip()
        nik = request.form.get('nik', '').strip()
        if no_polisi and nrkb:
            step = '2'
            result = {
                'no_polisi': no_polisi,
                'nrkb': nrkb,
                'no_rangka': no_rangka,
                'nik': nik,
            }
        else:
            step = '1'
    else:
        step = request.args.get('step', '1')
    return render_template('informasi_kendaraan.html', result=result,
                           step=step)

@app.route('/pembayaran')
@login_required
def pembayaran():
    return render_template('pembayaran.html')

if __name__ == '__main__':
    app.run(debug=True)
